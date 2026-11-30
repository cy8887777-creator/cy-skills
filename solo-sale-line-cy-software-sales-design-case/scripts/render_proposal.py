# -*- coding: utf-8 -*-
"""项目方案书 Word 渲染器：渲染器与数据分离，新项目只写数据文件。

用法：
    python render_proposal.py <数据模块名不带.py> <输出路径> [--client]
    python render_proposal.py <数据模块名> <输出路径> --check [--client]

数据模块放本目录（如 data_live.py），必须导出：
    META = {title, subtitle, info_lines(list), header_label,
            footer_prefix(默认"第 "), footer_suffix(默认" 页")}
    SECTIONS = [{title, level(1|2，默认1), paras:[段]}, ...]   # 至少 1 段
        段 = 文本字符串，或 (文本, 样式) 元组（元组长度必须为 2）。
        样式：normal(正文，首行缩进) / lead(导语，灰斜体) /
              bullet(缩进列表，项目符号由数据文本自带) /
              note(偏差备注，深蓝加粗) / plain(无缩进正文)
    TABLES = {表标识: {title, headers, widths, rows}}
        widths 为 cm 数值列表，len(widths)==len(headers) 且合计<=16.2；
        正文段中以 "[TABLE:表标识]" 占位引用，占位必须独占整段。

可选：
    对客版与对内版为两份数据文件（data_live.py 对内 / data_live_client.py 对客），
    对客文件生成前必须跑 `--check --client`：底牌关键词
    （成本、毛利、利润、删减顺序、底线、报价拆解、底牌）零命中方可导出；
    若正文合法使用"成本"等词触发误报，调整措辞而非移除扫描。

--check 机检项（任一不过退出码 1）：
    1) 数据形状：必填键齐全、段元组长度为 2、level∈{1,2}、
       widths 与 headers 等长且合计<=16.2；
    2) [TABLE:x] 占位必须独占整段且目标表存在，TABLES 无孤表；
    3) 每节至少 1 段；
    4) 编号交叉引用：正文/表格中"第X节/章"（中文/阿拉伯数字）与"附录X"引用必须指向
       真实章节；提及"附录"而无附录节 = 悬空引用 FAIL；
    5) 商务词扫描（报价/付款/折扣/工期）：任何模式命中即 FAIL（商务边界，硬规则2兜底）；
    6) --client 模式追加底牌关键词零命中（成本、毛利、利润、删减顺序、底线、报价拆解、
       底牌），扫描范围：正文段、表 title/headers/rows、META.info_lines/subtitle。
       发对客文档前必须跑 `--check --client`。
"""
import sys, os, re, argparse, importlib
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BLUE = RGBColor(0x1F, 0x4E, 0x79)
GREY = RGBColor(0x59, 0x59, 0x59)
DARK = RGBColor(0x26, 0x26, 0x26)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

TITLE_FONT = "微软雅黑"
TITLE_FONT_ASCII = "Microsoft YaHei"
BODY_FONT = "思源黑体 CN"
BODY_FONT_ASCII = "Source Han Sans CN"
BODY_SIZE = 11
INDENT = Pt(BODY_SIZE * 2)
CLIENT_FORBIDDEN = ("成本", "毛利", "利润", "删减顺序", "底线", "报价拆解", "底牌")
BUSINESS_FORBIDDEN = ("报价", "折扣", "工期", "付款节点")   # 商务条款词（硬规则2）：任何模式命中即 FAIL；"付款"（用户付款动作）不算
REQUIRED_KEYS = ("META", "SECTIONS", "TABLES")
CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def _cn2int(s):
    """中文数字（一~九十九）或阿拉伯数字 → int。"""
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    total, temp = 0, 0
    for ch in s:
        if ch == "十":
            total += (temp or 1) * 10
            temp = 0
        else:
            temp = CN_NUM.get(ch, 0)
    return total + temp


def strip_business_clause(text):
    """豁免商务边界声明句（含"商务"字样的子句），避免声明本身触发商务词扫描。"""
    return re.sub(r"[^；。]*商务[^；。]*[；。]?", "", text)


def set_font(run, family="body", size=BODY_SIZE, bold=False, color=DARK, italic=False):
    cn = TITLE_FONT if family == "title" else BODY_FONT
    asc = TITLE_FONT_ASCII if family == "title" else BODY_FONT_ASCII
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = asc
    run._element.rPr.rFonts.set(qn("w:eastAsia"), cn)
    return run


def add_run(p, text, size=BODY_SIZE, bold=False, color=DARK, italic=False, family="body"):
    return set_font(p.add_run(text), family, size, bold, color, italic)


def shade(p, fill="F2F2F2"):
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fill)
    pPr.append(shd)


def bottom_border(p, color="1F4E79", sz=12):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), str(sz))
    b.set(qn("w:space"), "4")
    b.set(qn("w:color"), color)
    pbdr.append(b)
    pPr.append(pbdr)


def add_field(p, instr, hint=""):
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), instr)
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = hint
    r.append(t)
    fld.append(r)
    p._p.append(fld)


def render_table(doc, table):
    tp = doc.add_paragraph()
    tp.paragraph_format.space_before = Pt(6)
    add_run(tp, table["title"], size=10, bold=True, color=BLUE)
    tbl = doc.add_table(rows=1, cols=len(table["headers"]))
    tbl.style = "Table Grid"
    # 表头行跨页重复
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    if trPr.find(qn('w:tblHeader')) is None:
        th = OxmlElement('w:tblHeader')
        trPr.append(th)
    tblPr = tbl._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    hdr = tbl.rows[0].cells
    for i, txt in enumerate(table["headers"]):
        hdr[i].width = Cm(table["widths"][i])
        cp = hdr[i].paragraphs[0]
        add_run(cp, str(txt), size=9.5, bold=True, color=WHITE)
        tcPr = hdr[i]._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), "1F4E79")
        tcPr.append(shd)
    for row in table["rows"]:
        rc = tbl.add_row().cells
        for i, val in enumerate(row):
            rc[i].width = Cm(table["widths"][i])
            add_run(rc[i].paragraphs[0], str(val), size=9.5)
    doc.add_paragraph()


def render_para(doc, item):
    if isinstance(item, str):
        item = (item, "normal")
    if len(item) != 2:
        raise ValueError(f"段元组长度必须为 2: {item!r}")
    text, style = item
    p = doc.add_paragraph()
    if style == "lead":
        add_run(p, text, size=10, color=GREY, italic=True)
        p.paragraph_format.space_after = Pt(8)
    elif style == "bullet":
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.space_after = Pt(2)
        prefix = "" if text[:1] in ("•", "-", "·", "·") else "• "
        add_run(p, prefix + text)
    elif style == "note":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = INDENT
        add_run(p, text, color=BLUE, bold=True)
    elif style == "plain":
        add_run(p, text)
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = INDENT
        add_run(p, text)
    return p


def build(META, SECTIONS, TABLES):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.top_margin, sec.bottom_margin = Cm(2.3), Cm(2.2)
    sec.left_margin, sec.right_margin = Cm(2.4), Cm(2.4)

    st0 = doc.styles["Normal"]
    st0.font.size = Pt(BODY_SIZE)
    st0.font.color.rgb = DARK
    st0.font.name = BODY_FONT_ASCII
    rpr = st0.element.get_or_add_rPr()
    rpr.get_or_add_rFonts().set(qn("w:eastAsia"), BODY_FONT)
    st0.paragraph_format.line_spacing = 1.5
    st0.paragraph_format.space_after = Pt(4)
    for sname, size in (("Heading 1", 15), ("Heading 2", 12.5)):
        st = doc.styles[sname]
        st.font.name = TITLE_FONT_ASCII
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = BLUE if size == 15 else DARK
        st.paragraph_format.space_before = Pt(18 if size == 15 else 14)
        st.paragraph_format.space_after = Pt(8 if size == 15 else 5)
        st.paragraph_format.keep_with_next = True
        rpr2 = st.element.get_or_add_rPr()
        rpr2.get_or_add_rFonts().set(qn("w:eastAsia"), TITLE_FONT)

    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_run(hp, META.get("header_label", ""), size=8, color=GREY)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(fp, META.get("footer_prefix", "第 "), size=8, color=GREY)
    add_field(fp, " PAGE ", "1")
    add_run(fp, META.get("footer_suffix", " 页"), size=8, color=GREY)

    t = doc.add_paragraph()
    add_run(t, META["title"], size=24, bold=True, color=DARK, family="title")
    st_ = doc.add_paragraph()
    st_.paragraph_format.space_after = Pt(8)
    add_run(st_, META["subtitle"], size=13, bold=True, color=BLUE, family="title")
    bottom_border(st_)
    for ln in META["info_lines"]:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.3
        shade(p)
        add_run(p, ln, size=9.5, color=GREY)
    doc.add_paragraph()

    toc_h = doc.add_paragraph()
    add_run(toc_h, "目　录", size=13, bold=True, color=BLUE, family="title")
    toc_p = doc.add_paragraph()
    add_field(toc_p, r'TOC \o "1-2" \h \z \u', "【在 Word 中全选后按 F9，即可自动生成目录】")

    for sec_item in SECTIONS:
        doc.add_heading(sec_item["title"], level=sec_item.get("level", 1))
        for item in sec_item.get("paras", []):
            text = item[0] if isinstance(item, tuple) else item
            m = re.fullmatch(r"\[TABLE:([\w\-]+)\]", text.strip())
            if m:
                render_table(doc, TABLES[m.group(1)])
                continue
            if "[TABLE:" in text:
                raise ValueError(f"占位 [TABLE:x] 必须独占整段，不得混入其他文字: {text[:40]!r}")
            render_para(doc, item)
    return doc


def section_texts(sec_item):
    texts = []
    for item in sec_item.get("paras", []):
        text = item[0] if isinstance(item, tuple) else item
        m = re.fullmatch(r"\[TABLE:([\w\-]+)\]", text.strip())
        if m:
            continue
        texts.append(text)
    return texts


def collect_problems(data, client):
    problems, hits = [], []
    for key in REQUIRED_KEYS:
        if not hasattr(data, key):
            problems.append(f"数据模块缺少必填导出: {key}")
    if problems:
        return problems, hits
    qs = []
    sec_texts = []
    for sec_item in data.SECTIONS:
        paras = sec_item.get("paras", [])
        if not paras:
            problems.append(f"章节无正文: {sec_item['title']}")
        for item in paras:
            if not (isinstance(item, (tuple, list)) and len(item) == 2) and not isinstance(item, str):
                problems.append(f"段格式错误（应为 文本 或 (文本,样式)）: {str(item)[:40]!r}")
                continue
            text = item[0] if isinstance(item, tuple) else item
            style = item[1] if isinstance(item, tuple) else "normal"
            if style not in ("normal", "lead", "bullet", "note", "plain"):
                problems.append(f"未知样式 {style!r}: {text[:30]!r}")
            if sec_item.get("level", 1) not in (1, 2):
                problems.append(f"level 只支持 1|2: {sec_item['title']}")
            sec_texts.append((sec_item["title"], text))
    table_refs = set()
    for tid, table in data.TABLES.items():
        ws = table.get("widths", [])
        if len(ws) != len(table.get("headers", [])):
            problems.append(f"表 {tid}: widths 与 headers 数量不一致")
        elif sum(ws) > 16.2:
            problems.append(f"表 {tid}: widths 合计 {sum(ws):.1f}cm 超 16.2cm")
        if "[" in table.get("title", ""):
            problems.append(f"表 {tid}: title 中不得使用 [TABLE:x] 占位")
        cells = [table.get("title", ""), " ".join(str(h) for h in table.get("headers", []))]
        for row in table.get("rows", []):
            cells += [str(c) for c in row]
        sec_texts.append((f"表{tid}", "\n".join(cells)))
    for src, text in sec_texts:
        for m in re.finditer(r"\[TABLE:([\w\-]+)\]", text):
            table_refs.add(m.group(1))
            if m.group(1) not in data.TABLES:
                problems.append(f"{src}: 引用的表不存在 [{m.group(1)}]")
        for w in BUSINESS_FORBIDDEN:
            if w in strip_business_clause(text):
                problems.append(f"{src}: 含商务词\"{w}\"（商务边界，方案书不得出现）")
        if client:
            for w in CLIENT_FORBIDDEN:
                if w in text:
                    hits.append((src, w))
    for tid in data.TABLES:
        if tid not in table_refs:
            problems.append(f"孤表未被引用: {tid}")
    # 编号交叉引用扫描："第X节/章"（中文/阿拉伯数字、容忍空格）与"附录X"必须指向真实章节
    sec_titles = [s["title"] for s in data.SECTIONS]
    sec_nums = set()
    appendix_names = []
    for t in sec_titles:
        m = re.match(r"\s*([一二三四五六七八九十]{1,3}|\d+)[、\.．]", t)
        if m:
            sec_nums.add(_cn2int(m.group(1)))
        if t.strip().startswith("附录"):
            appendix_names.append(t.strip())
    for src, text in sec_texts:
        for m in re.finditer(r"第\s*([一二三四五六七八九十]{1,3}|\d+)\s*[节章]", text):
            if _cn2int(m.group(1)) not in sec_nums:
                problems.append(f"{src}: 引用\"第{m.group(1)}节/章\"无对应章节")
        for m in re.finditer(r"附录\s*([A-Za-z0-9]+)?", text):
            tag = (m.group(1) or "").strip()
            if not appendix_names:
                problems.append(f"{src}: 提及\"附录\"但文档无附录节（悬空引用）")
                break
            if tag and not any(tag in a for a in appendix_names):
                problems.append(f"{src}: 引用\"附录{tag}\"无对应附录节")
    meta_texts = [data.META.get("subtitle", ""), " ".join(data.META.get("info_lines", []))]
    for text in meta_texts:
        for w in BUSINESS_FORBIDDEN:
            if w in strip_business_clause(text):
                problems.append(f"META: 含商务词\"{w}\"（商务边界，方案书不得出现）")
    if client:
        for text in meta_texts:
            for w in CLIENT_FORBIDDEN:
                if w in text:
                    hits.append(("META", w))
    if hits:
        problems.append("对客版含底牌关键词: " + "; ".join(f"{src}→{w}" for src, w in hits))
    return problems, hits


def check(data, client=False):
    problems, hits = collect_problems(data, client)
    if hits:
        print("对客版含底牌关键词:", "; ".join(f"{src}→{w}" for src, w in hits))
    if problems:
        print("--check 未通过:")
        for p in problems:
            print("  -", p)
        return False
    print("--check: 通过", "（对客模式，底牌扫描零命中）" if client else "")
    return True


def client_scan(data):
    problems, hits = collect_problems(data, client=True)
    if hits:
        print("对客版含底牌关键词，禁止导出:")
        for src, w in hits:
            print(f"  - {src} → {w}")
        return False
    return True


def load_data(name):
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    return importlib.import_module(name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--client", action="store_true")
    args = ap.parse_args()
    data = load_data(args.data)
    if args.check:
        sys.exit(0 if check(data, args.client) else 1)
    if args.client and not client_scan(data):
        sys.exit(1)
    if not args.out:
        ap.error("缺少输出路径")
    doc = build(data.META, data.SECTIONS, data.TABLES)
    doc.save(args.out)
    print("saved:", args.out)


if __name__ == "__main__":
    main()

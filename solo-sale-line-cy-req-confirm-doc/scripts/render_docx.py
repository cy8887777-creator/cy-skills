# -*- coding: utf-8 -*-
"""需求澄清清单 Word 渲染器：渲染器与数据分离，新项目只写数据文件。

用法：
    python render_docx.py <数据模块名> <输出路径>
    python render_docx.py <数据模块名> <输出路径> --check

数据模块放本目录（如 data_example.py），必须导出：
    META = {title, subtitle, info_lines(list), header_label,
            footer_prefix(默认"第 "), footer_suffix(默认" 页")}
    FOREWORD = [段落文本, ...]            # 其中需含"共N题"字样供 --check 机检（N 为阿拉伯数字，无空格）
    CHAPTERS = [{name, intro, qs:[题字典]}, ...]
    ISSUES_INTRO = str                     # 末章引言
    ISSUES = [条目文本, ...]
可选导出：
    ISSUES_HEADING = str                   # 末章标题；默认值无序号（"两份文件不一致之处与确认原则（说明，不是问题）"）。
                                           # 末章需要序号（如跟在"六、"之后的"七、"）时必须显式导出并自带序号
    ASSUMPTIONS = [条目文本, ...]          # 附录《默认假设》条目（"如无明确要求，按 X 设计"），渲染在末章之后

题字典字段：
    no, title, pri(bool), bg 必填；
    judge（事实确认题可为空串）、ask、opts([(文本,是否推荐),...])、
    cond（跳过条件后缀，如"（若Q7选A可跳过）"）、extra（补充行列表）、
    sub（子问列表 [(小标题, 选项列表或None), ...]，每项一段、数量不限；存在时 ask 仍会渲染在子问之前）、
    table（题附件勾选表 {title, headers, widths(cm数值，合计<=16.2), rows}）。

--check 机检项（任一不过退出码为 1）：
    1) 题号格式合法且连续；2) 前言"共N题"与实际题数一致；3) 全部"见Qn"（含复合写法
    "见Q17、Q19"与范围写法"见Q7-Q9"）及"若Qn选"跳过引用的目标题存在，扫描范围含题标题；
    4) 每题必填字段齐全；5) 勾选表 widths 合计 <= 16.2。
    前言段落按约定不含题号引用。优先数与引用的业务语义需人工复核。
"""
import sys, os, re, argparse, importlib
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BLUE = RGBColor(0x1F, 0x4E, 0x79)
RED = RGBColor(0xC0, 0x00, 0x00)
GREY = RGBColor(0x59, 0x59, 0x59)
DARK = RGBColor(0x26, 0x26, 0x26)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

TITLE_FONT = "微软雅黑"
TITLE_FONT_ASCII = "Microsoft YaHei"
BODY_FONT = "思源黑体 CN"
BODY_FONT_ASCII = "Source Han Sans CN"
BODY_SIZE = 11
INDENT = Pt(BODY_SIZE * 2)
DEFAULT_ISSUES_HEADING = "两份文件不一致之处与确认原则（说明，不是问题）"
REQUIRED_FIELDS = ("no", "title", "pri", "bg")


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


def cell_shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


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


def question_texts(q):
    """收集一题的全部文本字段（含标题），供引用扫描。"""
    texts = [q.get("title", ""), q.get("bg", ""), q.get("judge") or "", q.get("cond") or "", q.get("ask") or ""]
    texts += [t for t, _ in q.get("opts") or []]
    texts += list(q.get("extra") or [])
    for stitle, sopts in q.get("sub") or []:
        texts.append(stitle)
        if sopts:
            texts += [t for t, _ in sopts]
    table = q.get("table") or {}
    texts.append(table.get("title", ""))
    for row in table.get("rows") or []:
        texts += [str(c) for c in row]
    return [t for t in texts if t]


def expand_refs(joined):
    """解析全部见Qn引用（含复合与范围写法），返回目标题号集合。"""
    ids = set()
    for m in re.finditer(r"见Q(\d+)\s*-\s*Q?(\d+)", joined):
        ids.update(range(int(m.group(1)), int(m.group(2)) + 1))
    joined = re.sub(r"见Q\d+\s*-\s*Q?\d+", "", joined)
    for m in re.finditer(r"见Q(\d+)((?:[、,]\s*Q?\d+)*)", joined):
        ids.add(int(m.group(1)))
        ids.update(int(n) for n in re.findall(r"\d+", m.group(2)))
    return ids


def expand_skip_refs(joined):
    return {int(m.group(1)) for m in re.finditer(r"若Q(\d+)选", joined)}


def validate(qs):
    problems = []
    for q in qs:
        missing = [f for f in REQUIRED_FIELDS if q.get(f) in (None, "")]
        has_body = q.get("ask") or q.get("opts") or q.get("sub")
        if not has_body:
            missing.append("ask/opts/sub 至少一项")
        if missing:
            problems.append(f"{q.get('no', '?')} 缺字段: {', '.join(missing)}")
    return problems


def check(data):
    qs = [q for ch in data.CHAPTERS for q in ch["qs"]]
    nums, fmt_bad = [], []
    for q in qs:
        m = re.match(r"Q(\d+)$", q.get("no", ""))
        if m:
            nums.append(int(m.group(1)))
        else:
            fmt_bad.append(q.get("no", "<空>"))
    for t in getattr(data, "ASSUMPTIONS", []) or []:
        pass
    pri = sum(1 for q in qs if q.get("pri"))
    continuous = nums == list(range(1, len(nums) + 1))
    m = re.search(r"共(\d+)题", " ".join(data.FOREWORD))
    declared = int(m.group(1)) if m else None
    count_ok = declared == len(qs)

    problems = validate(qs)
    if fmt_bad:
        problems.append("题号格式非法（应为 Q数字）: " + ", ".join(fmt_bad))
    wide = []
    for q in qs:
        table = q.get("table") or {}
        if table and sum(table.get("widths", [])) > 16.2:
            wide.append(q["no"])
    if wide:
        problems.append("勾选表 widths 合计超 16.2cm: " + ", ".join(wide))
    global_texts = [data.ISSUES_INTRO, " ".join(data.ISSUES)]
    global_texts += [ch["intro"] for ch in data.CHAPTERS]
    refs_by_source = []
    all_ids = set()
    for q in qs:
        joined = "\n".join(question_texts(q))
        ids = expand_refs(joined) | expand_skip_refs(joined)
        if ids:
            refs_by_source.append((q["no"], ids))
        all_ids |= ids
    joined_global = "\n".join(global_texts)
    gids = expand_refs(joined_global) | expand_skip_refs(joined_global)
    if gids:
        refs_by_source.append(("末章/导语", gids))
    all_ids |= gids
    valid_ids = set(nums)
    broken = {src: sorted(ids - valid_ids) for src, ids in refs_by_source if ids - valid_ids}

    print("题目数:", len(qs), " 优先:", pri, " 编号连续:", continuous,
          " 前言声明题数:", declared, " 一致:", count_ok)
    print("引用清单（来源 -> 目标，逐条人工复核语义对应）:")
    for src, ids in refs_by_source:
        print(f"  {src} -> {sorted(ids)}")
    if broken:
        print("悬空引用（目标题不存在）:", broken)
    if problems:
        print("字段缺失:", problems)

    ok = continuous and count_ok and not broken and not problems
    print("--check:", "通过" if ok else "未通过")
    return ok


def build(META, FOREWORD, CHAPTERS, ISSUES_INTRO, ISSUES, ISSUES_HEADING=None, ASSUMPTIONS=None):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.top_margin, sec.bottom_margin = Cm(2.3), Cm(2.2)
    sec.left_margin, sec.right_margin = Cm(2.4), Cm(2.4)

    set_font_style(doc, "Normal")
    normal_pf = doc.styles["Normal"].paragraph_format
    normal_pf.line_spacing = 1.5
    normal_pf.space_after = Pt(4)
    for sname, size, sp_before, sp_after in (("Heading 1", 15, 18, 8), ("Heading 2", 12, 14, 5)):
        st = doc.styles[sname]
        st.font.name = TITLE_FONT_ASCII
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = BLUE if size == 15 else DARK
        st.paragraph_format.space_before = Pt(sp_before)
        st.paragraph_format.space_after = Pt(sp_after)
        st.paragraph_format.keep_with_next = True
        rpr = st.element.get_or_add_rPr()
        rpr.get_or_add_rFonts().set(qn("w:eastAsia"), TITLE_FONT)

    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_run(hp, META.get("header_label", ""), size=8, color=GREY)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_run(fp, META.get("footer_prefix", "第 "), size=8, color=GREY)
    add_field(fp, " PAGE ", "1")
    add_run(fp, META.get("footer_suffix", " 页"), size=8, color=GREY)

    t = doc.add_paragraph()
    t.paragraph_format.space_before = Pt(6)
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
    hint = doc.add_paragraph()
    add_run(hint, "（目录为自动域：打开文档后按 Ctrl+A 全选、再按 F9 更新）", size=8.5, color=GREY)

    doc.add_heading("前言", level=1)
    for tx in FOREWORD:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = INDENT
        add_run(p, tx)

    for ch in CHAPTERS:
        doc.add_heading(ch["name"], level=1)
        ip = doc.add_paragraph()
        add_run(ip, ch["intro"], size=10, color=GREY, italic=True)
        ip.paragraph_format.space_after = Pt(8)
        for q in ch["qs"]:
            render_question(doc, q)

    doc.add_heading(ISSUES_HEADING or DEFAULT_ISSUES_HEADING, level=1)
    ip = doc.add_paragraph(); ip.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_run(ip, ISSUES_INTRO, size=10, color=GREY, italic=True)
    for it in ISSUES:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.55)
        p.paragraph_format.space_after = Pt(3)
        add_run(p, it)
    if ASSUMPTIONS:
        doc.add_heading("附录：默认假设（如无明确要求，按以下设计，贵方可逐条否决）", level=1)
        for it in ASSUMPTIONS:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.55)
            p.paragraph_format.space_after = Pt(3)
            add_run(p, it)
    return doc


def render_question(doc, q):
    h = doc.add_heading("", level=2)
    add_run(h, q["no"] + "　", size=12, bold=True, color=BLUE, family="title")
    add_run(h, q["title"], size=12, bold=True, color=DARK, family="title")
    if q.get("cond"):
        add_run(h, q["cond"], size=10, color=GREY)
    if q.get("pri"):
        add_run(h, "　【优先】", size=10.5, bold=True, color=RED)
    p1 = doc.add_paragraph(); p1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p1.paragraph_format.first_line_indent = INDENT
    add_run(p1, "背景与常见做法：", bold=True, color=BLUE)
    add_run(p1, q["bg"])
    if q.get("judge"):
        p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p2.paragraph_format.first_line_indent = INDENT
        add_run(p2, "我们的判断：", bold=True, color=BLUE)
        add_run(p2, q["judge"])
    if q.get("ask"):
        pa = doc.add_paragraph()
        add_run(pa, q["ask"])
    if q.get("sub"):
        for stitle, sopts in q["sub"]:
            ps = doc.add_paragraph()
            ps.paragraph_format.space_before = Pt(3)
            add_run(ps, stitle, bold=True)
            render_opts(doc, sopts or [])
            if sopts is None:
                pe = doc.add_paragraph()
                pe.paragraph_format.left_indent = Cm(0.55)
                add_run(pe, "请直接说明：____________________________________", size=10.5)
    else:
        render_opts(doc, q.get("opts") or [])
    for ex in q.get("extra") or []:
        pe = doc.add_paragraph()
        pe.paragraph_format.left_indent = Cm(0.55)
        pe.paragraph_format.space_before = Pt(3)
        add_run(pe, ex, size=10, color=GREY, italic=True)
    render_table(doc, q.get("table"))


def render_opts(doc, opts):
    for text, rec in opts:
        po = doc.add_paragraph()
        po.paragraph_format.left_indent = Cm(0.55)
        po.paragraph_format.space_after = Pt(2)
        po.paragraph_format.line_spacing = 1.3
        add_run(po, text, bold=rec, color=(BLUE if rec else DARK))
        if rec:
            add_run(po, "（推荐）", bold=True, color=RED)


def render_table(doc, table):
    if not table:
        return
    tp = doc.add_paragraph()
    tp.paragraph_format.space_before = Pt(6)
    add_run(tp, table["title"], size=10.5, bold=True, color=BLUE)
    tbl = doc.add_table(rows=1, cols=len(table["headers"]))
    tbl.style = "Table Grid"
    hdr = tbl.rows[0].cells
    for i, txt in enumerate(table["headers"]):
        hdr[i].width = Cm(table["widths"][i])
        cp = hdr[i].paragraphs[0]
        add_run(cp, txt, size=9.5, bold=True, color=WHITE)
        cell_shade(hdr[i], "1F4E79")
    for row in table["rows"]:
        rc = tbl.add_row().cells
        for i, val in enumerate(row):
            rc[i].width = Cm(table["widths"][i])
            color = GREY if (i > 0 and i == len(row) - 1) else DARK
            add_run(rc[i].paragraphs[0], str(val), size=9.5, color=color)
    doc.add_paragraph()


def set_font_style(doc, name):
    st = doc.styles[name]
    st.font.size = Pt(BODY_SIZE)
    st.font.color.rgb = DARK
    st.font.name = BODY_FONT_ASCII
    rpr = st.element.get_or_add_rPr()
    rpr.get_or_add_rFonts().set(qn("w:eastAsia"), BODY_FONT)


def load_data(name):
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    return importlib.import_module(name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("out")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    data = load_data(args.data)
    if args.check:
        sys.exit(0 if check(data) else 1)
    doc = build(data.META, data.FOREWORD, data.CHAPTERS, data.ISSUES_INTRO, data.ISSUES,
                getattr(data, "ISSUES_HEADING", None), getattr(data, "ASSUMPTIONS", None))
    doc.save(args.out)
    print("saved:", args.out)


if __name__ == "__main__":
    main()

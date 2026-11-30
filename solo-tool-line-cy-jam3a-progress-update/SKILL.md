---
name: solo-tool-line-cy-jam3a-progress-update
description: 更新 Jam3a 开发进度看板（jam3a-progress.pages.dev）的进度数据并重新部署上线。当用户说"更新进度 / 更新看板 / 刷新进度数据 / 进度看板发版 / 进度评估"时使用。流程 = 四仓库代码实查评估 → 更新 data.js（中英双语、文案说人话）→ 本地验证 → 部署 Cloudflare Pages。
---

# Jam3a 进度看板更新

## 资产位置（全部固定路径）

| 资产 | 路径 |
|---|---|
| 看板 | `d:\ai program\jam3a-dev\dashboard\`（index.html = 壳，data.js = 数据；**日常只改 data.js**） |
| 线上 | https://jam3a-progress.pages.dev （Cloudflare Pages 项目 `jam3a-progress`，2026-11-25 建） |
| 仓库 1 | `d:\ai program\jam3a-dev\platform-admin`（管理后台后端 Java） |
| 仓库 2 | `d:\ai program\jam3a-dev\platform-vue`（管理后台前端 Vue） |
| 仓库 3 | `d:\ai program\jam3a-dev\cloud`（APP 接口服务 Java 微服务） |
| 仓库 4 | `d:\ai program\jam3a-dev\app`（APP 端 Flutter） |
| CF token | `d:\ai program\JAM3A\.claude-tmp\cloudflare-token.txt`（Pages Edit 权限） |
| CF 账户 | `9af1d6b176bb9c41854f4c76405116e3` |

## 更新流程

### 0. 拉取四仓库最新代码（评估前必做，不做会误判"无增量"）

```bash
for r in platform-admin platform-vue cloud app; do
  git -C "d:/ai program/jam3a-dev/$r" pull --rebase 2>&1 | tail -1
done
```

- platform-admin / platform-vue 的 origin 内嵌 Pages token 认证；app 是 SSH（39.101.160.11，本机 key 已配好）——均可无交互 pull
- pull 后对比各仓库 HEAD 与 data.js 中 `updatedAt` 时点的状态，再决定增量评估范围

### 1. 评估各线进度（按工作量，感性+实证混合）

- 可派 2-3 个**并行子代理**分仓库实查（只读），每路产出：percent + 依据（具体文件证据）+ 疑点清单（全数列出不过滤）
- 优先级：**项目经理口头口径 > 代码实证 > 文档**（文档会漂移，decision：需求决策记录 > 原型代码 > 合同）
- 评估思路是**按工作量算，不是机械数文件**——页面数≠工作量（588 页设计稿 ≠ 工程会做的页面数），复杂场景一条链路顶几十个轻页面
- 数据已有基础时（data.js 里上一版），只做增量核对：上版标的"待核实"项和用户新口头信息优先

### 2. 更新 data.js

- **文案标准（红线）**：完整句子、有上下文；**禁止代码变量名/文件名/组件名上板**（如 el-empty、kSudApps、dio、jam_group_role）；行业通用词可用（联调/冒烟/验收/上线）；每句话让不懂代码的人看懂在说什么事
- **中英字段对**：每个文本字段配 `xxxEn`；英文缺失时英文页自动回退中文
- **状态三态严格区分，不混标**：开发完成（代码写完）≠ 联调完成（两端对齐）≠ 冒烟/验收完成
- 数据结构照抄现有字段（lines[].summary.percent / label / sub / gaps[] / auditNote / modules[]）；**壳 index.html 不改**（除非用户要求改结构）
- 总进度 = hero.basis 权重×进度加权（权重表改动必须用户拍板，5% 步长取整）
- **改 data.js 前先 Read/grep 目标块的实际文本**——多会话环境下文件可能已被并行修改，凭记忆写 old_string 会连续失配（实测连失 3 次）

### 2.5 数据准确性自检（灌板后、本地验证前必做）

**repoActivity 提交留痕的铁律（2026-11-30 实测教训：凭记忆写错 4 处日期、漏录 29/33 条提交）：**

- **每条提交的日期和说明必须来自 `git log --format="%ad|%s" --date=short` 的实际输出**，禁止凭记忆或印象写——记忆里的日期几乎必错
- **weekly 计数必须来自 `git log --since="7 days ago" --oneline | wc -l`**，禁止估算（实测 cloud 真实 33 条，凭印象写 8——差 4 倍）
- **逐条对照录全，尤其大提交**："组件库落地/40 件组件/工单系列"这类大提交漏一条就是漏掉一个阶段；抓完 git log 后与 data.js 逐条对日期+关键词，不符即重写
- **删条目/改状态后 grep 验证零残留**（如删广告项后 `grep "广告（AdMob" data.js` 必须为 0）
- **提交信息可概括性转写（说人话标准），但日期、数量、仓库名必须与 git 输出逐字一致**

### 3. 本地验证

浏览器打开 `dashboard/index.html` 确认渲染正常（或 playwright 截图，测试脚本模式：收集 console error + 全页截图）。中文英文两个语言都点一遍。

### 4. 部署（直连 + 无空格目录）

```bash
# ① 复制到无空格 ASCII 目录（仓库路径含空格，CF API 会拒收）
mkdir -p /c/jp-dist && cp d:/ai\ program/jam3a-dev/dashboard/{index.html,data.js} /c/jp-dist/
cd /c/jp-dist

# ② 代理探测：9567 通才走代理，不通必须 unset（硬 export 代理会 fetch failed，直连实测可达）
if curl -s -o /dev/null --max-time 3 -x http://127.0.0.1:9567 https://api.cloudflare.com/client/v4/ 2>/dev/null; then
  export HTTPS_PROXY=http://127.0.0.1:9567 HTTP_PROXY=http://127.0.0.1:9567
else
  unset HTTPS_PROXY HTTP_PROXY
fi

# ③ 凭据 + 部署（--branch=main 确保推生产分支）
export CLOUDFLARE_API_TOKEN=$(tr -d '[:space:]' < "d:/ai program/JAM3A/.claude-tmp/cloudflare-token.txt")
export CLOUDFLARE_ACCOUNT_ID=9af1d6b176bb9c41854f4c76405116e3
npx wrangler pages deploy . --project-name jam3a-progress --branch=main
```

**部署后验证（2026-11-27 教训）**：
- ⚠️ **不要 curl `/index.html` 验证**——CF Pages 会把 `/index.html` 301 重定向到 `/`（空响应体），curl 不跟随会误判成"0 字节空文件"（本次误判折腾了 5 轮排查）
- ✅ 正确验证：`curl -s --compressed "https://jam3a-progress.pages.dev/" | grep -c "ov-table"`（看根路径+解压后内容）；或 playwright 直接打开线上截图
- 部署偶发 DNS 瞬时失败（Unable to resolve）——重试一次即可，不是持续故障
- 中间目录 `/c/jp-dist*/` 会残留 wrangler 自动生成的 wrangler.jsonc/.assetsignore/.wrangler——定期清理，避免干扰部署行为

## 坑位（实锤过，别再踩）

- **`--force` 只在首次建项目时用**（2026-11-25 已建完）：日常部署加 --force 会走错 Workers API 报 403（token 只有 Pages 权限）
- **新版 wrangler（4.168+）把 Pages 委托给 Workers API**——create/deploy 报 403 Forbidden 时，先确认是不是忘了/多加了 --force
- **代理 9567 没开时硬 export HTTPS_PROXY → fetch failed**（直连 api.cloudflare.com 实测可达）；探测逻辑见上方部署段
- 仓库路径含空格 → 产物必须复制到无空格目录再 deploy（CF API 拒绝特殊字符路径）
- wrangler 不在各仓库依赖里，`npx` 走全局缓存

## 红线

- 不改 index.html 壳（结构改动需用户明确要求）
- 权重表 / 总进度百分比的口径改动需用户拍板
- 密钥、口令、内部凭据一律不上看板
- 部署前必须本地验证过（用户没喊"发线上"不要主动部署）
- **用户说过"别发"后，即使随后调用了本技能，也默认只做本地更新，部署前再次向用户确认**

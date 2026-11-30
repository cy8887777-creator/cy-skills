---
name: flow-brand-line-cy-brand-plan-pipeline
description: "品牌/市场任务总入口编排：先问品牌主战场完成市场路由（海外→solo-brand-line-arnab-*-en 系 27 技能；中国大陆→solo-brand-line-cy-*-cn 系，未建的如实告知），再按任务类型分发到对应 solo 技能产出方案；多任务需求按全案链依赖序串行（审计→战略→命名→信息→语气→故事，上游产出喂下游、每步用户拍板），方案定稿后可接力 docx/pptx 技能成稿交付。触发：用户提任何品牌、命名、定位、营销、推广、投放、达人、UGC、邮件营销、应用商店优化类需求，或不知道该用哪个品牌技能时由本技能判定路由。不适用：纯产品设计/PRD/界面类需求（走 prd/ui 线）。"
---

# flow-brand-line-cy-brand-plan-pipeline · 品牌方案流水线

> **定位：调度器，不亲自产方案。** 本技能只做路由、分发、串链；方案本体由 solo 技能产出。

**执行公式**：客户需求 → 市场路由 → 建档检查 → 任务分发/全案链 → 成稿接力

---

## Phase 0: 需求澄清 + 市场路由（必答先行）

**第一问固定问品牌主战场**，不假设市场：

- **海外**（欧美/中东/东南亚/拉美/北非）→ 路由到 en 系（`solo-brand-line-arnab-*-en`，27 个已建）
- **中国大陆** → 路由到 cn 系（`solo-brand-line-cy-*-cn`）。**8 个已全部建成**：strategy-plan-cn / naming-gen-cn / positioning-plan-cn / audience-persona-gen-cn / health-audit-cn / messaging-plan-cn / voice-guide-cn / story-writer-cn。仍无 cn 规划的（宣言/竞品/视觉/手册/包装/重塑/架构/度量/联名及国内独立生态类）→ 如实告知（见硬规矩 3 的处置话术）
- **海外+大陆并行**（如同一品牌两套市场打法）→ 按任务分别路由；品牌档案共用（见 Phase 1）

同时澄清：任务是一个点还是一套全案（影响走 Phase 2 单点分发还是 Phase 3 全案链）。

---

## Phase 1: 建档检查（公共前置）

检查 `.agents/brand-context.md` 是否存在（由 solo-brand-line-arnab-brand-profile-setup-en 建档）：

| 场景 | 动作 |
|---|---|
| 不存在 + 本次任务 ≥2 个技能 | 先建档（海外调 profile-setup-en；大陆场景内联采集中文档案），再干活 |
| 已存在 | 直接读，不重复问用户 |
| 单一轻任务 | 可跳过建档，内联采集 |

---

## Phase 2: 任务分发路由表（单点任务走这里）

| 客户的问题 | 海外路由（en，已建） | 大陆路由（cn） |
|---|---|---|
| 整体品牌规划/报告 | brand-strategy-plan-en | brand-strategy-plan-cn |
| 起名 | brand-naming-gen-en | brand-naming-gen-cn |
| 定位 | brand-positioning-plan-en | brand-positioning-plan-cn |
| 用户是谁/画像 | audience-persona-gen-en | audience-persona-gen-cn |
| 品牌体检/总感觉不对 | brand-health-audit-en | brand-health-audit-cn |
| 广告语/统一口径 | brand-messaging-plan-en | brand-messaging-plan-cn |
| 品牌故事 | brand-story-writer-en | brand-story-writer-cn |
| 语气规范 | brand-voice-guide-en | brand-voice-guide-cn |
| 品牌宣言 | brand-manifesto-writer-en | 无 cn 规划 |
| 竞品品牌分析 | competitor-brand-scan-en | 可参考 en 框架+中文输出 |
| 视觉 brief | visual-identity-brief-en | 无 cn 规划（国内视觉需求可走 UI 线） |
| 品牌手册 | brand-guidelines-doc-en | 无 cn 规划 |
| 包装 brief | packaging-design-brief-en | 无 cn 规划 |
| 品牌重塑 | rebrand-transition-plan-en | 无 cn 规划 |
| 多品牌架构 | brand-architecture-plan-en | 无 cn 规划 |
| 品牌度量 | brand-metric-framework-en | 无 cn 规划 |
| 联名/IP 合作 | brand-partnership-plan-en | 无 cn 规划 |
| 商城增长（DTC） | ecom-growth-plan-en | 无 cn（国内电商是独立生态，将来另建） |
| 邮件营销 | edm-flow-plan-en | 无 cn（国内邮件场景弱） |
| WhatsApp 运营 | whatsapp-ops-plan-en | 不适用（国内无此渠道） |
| UGC 体系 | ugc-ops-plan-en | 无 cn（国内种草是独立生态，将来另建） |
| B2B 品牌营销 | b2b-brand-plan-en | 无 cn 规划 |
| 应用商店优化（ASO） | aso-optimizer-en | 无 cn（华为/小米/应用宝是独立生态，将来另建） |
| Meta 投放 | meta-ads-plan-en | 不适用（国内对应是巨量/千川，将来另建） |
| Google 投放 | google-ads-plan-en | 无 cn（国内对应是百度/巨量，将来另建） |
| KOL 达人合作 | kol-campaign-plan-en | 无 cn（国内达人生态，将来另建） |

**未建项处置话术**：如实告知"该场景 cn 版未建"，给两个选项让用户挑：
a) 用对应 en 版技能框架 + 现场中文输出（方法论通用的场景适用；文化绑定层如命名/广告语不适用）
b) 不走技能，直接现场做

---

## Phase 3: 全案链（客户要"整套品牌方案"走这里）

按依赖序串行，**上游产出摘要喂下游**：

```
brand-health-audit（现状体检，可选起点）
      ↓
brand-strategy-plan（主干出口）
      ↓
brand-naming-gen（定名）
      ↓
brand-messaging-plan（信息架构+广告语）
      ↓
brand-voice-guide（语气规范）
      ↓
brand-story-writer（品牌故事）
      ↓
brand-guidelines-doc（汇总成手册，可选收尾）
```

**链上规则**：
- 每步产出后给用户过目、拍板再进下一步——禁止一口气跑完整链不确认
- 上游未做而下游需要 → 引导先补上游，禁止跳过依赖硬编
- 投放/渠道类（meta/google/aso/kol/edm/whatsapp/ugc/ecom）**不进全案链**，按需单点调（它们是增长动作，不是品牌定义）
- 大陆全案：cn 版全链已齐（audit / strategy / naming / messaging / voice / story 均有 cn 版），直接按链串行

---

## Phase 4: 成稿接力

方案在会话内以 markdown 输出。用户要交付文档时：

- **Word 交付** → 调 documents:docx 技能
- **PPT 提案** → 调 presentations:pptx 技能
- 成稿前核对：所有经验值/无出处数字的标注（"行业经验值无官方来源"类）在交付稿中**原样保留**，禁止洗掉标注冒充实证数据

---

## 硬规矩

1. **不亲自写方案**——方案本体归 solo 技能；本技能越权代写即违规
2. **市场路由必问先行**——任何品牌任务第一问先定主战场，禁止假设
3. **cn 未建如实告知**——禁止拿 en 系冒充国内方案（命名/广告语等文化绑定层会产出翻译腔露馅），按 Phase 2 处置话术给选项
4. **全案链每步拍板**——串行推进但用户确认节奏由用户掌握
5. **数字标注纪律**——经验值/无出处数字的标注在方案与交付稿中保留，不洗稿

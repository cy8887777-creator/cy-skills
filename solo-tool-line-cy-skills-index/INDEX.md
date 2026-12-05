# cy 技能库总索引

> 更新：2026-12-05 新增 test 线 4 技能（pk 社区收编：agentic E2E/接口断言/落库断言/AI 用例生成，全部已推 GitHub）。2026-12-03 新增 tool 线 1 技能（daymade 社区收编：照片转扫描件）。2026-12-01 新增 brand 线 36 技能（arnab 收编 en 版 27 + cy 重写 cn 版 8 + flow 总入口，全部已推 GitHub）。2026-11-24 加注可见性。名字格式 `{类型}-{线}-{作者}-{能力}`；【手动】= 需用户点名不自动触发。
> 可见性标记：**【公开】**=已入库 GitHub cy-skills 仓库；**【私人】**=涉及个人/公司隐私，不上仓库；**【不上库】**=用户裁决不入库（社区技能/插件配套/残留）。查用法读技能自身 SKILL.md。

## sale 线（售前）
- `solo-sale-line-cy-sale-case-gen`【公开】｜IT 项目售前方案书生成（10 章节结构，信息不全主动追问）

## prd 线（需求文档）
- `solo-prd-line-X-prd-analyzer`【公开】｜从代码/文档生成 PRD
- `solo-prd-line-X-prd-auditor`【公开】｜PRD 六维度审计
- `solo-prd-line-X-prd-generator`【公开】｜方案书转标准 PRD
- `solo-prd-line-X-prd-generator-pro`【公开】｜PRD 生成增强版（自检循环）
- `solo-prd-line-X-prd-merger`【公开】｜新旧 PRD 增量合并
- `solo-prd-line-matt-write-prd`【公开】｜访谈+代码勘察写 PRD 并发 GitHub issue

## doc 线（文档与方法论）
- `solo-doc-line-cy-page-annotation`【公开】｜产品原型页面旁批行文规则
- `solo-doc-line-anthropic-skill-creator`【不上库】｜创建高效技能的指南
- `solo-doc-line-matt-research`【公开】｜高可信度来源调研，沉淀 Markdown
- `solo-doc-line-matt-skill-router`【公开】【手动】｜matt 系技能路由导航图
- `solo-doc-line-matt-teach`【公开】【手动】｜跨会话长期课程教学
- `solo-doc-line-matt-writing-great-skills`【公开】【手动】｜技能写作方法论（写 SKILL.md 前参考）
- `solo-doc-line-X-skill-dual-review`【公开】｜双轴技能评审器（cy 技能入库审核用）

## ue-ui 复合线（效果图表包全链）
- `flow-ux-ui-line-cy-hifi-design`【公开】｜需求→高保真效果图图包全链管线（盘问→质检→选型→精修→全量出图→可编辑版）

## ue 线（原型）
- `flow-ue-line-xjk-prototype-factory`【不上库】｜原型生产流水线（资料解析→需求澄清→出稿，轻/中/重三档）
- `flow-ue-line-xjk-hifi-prototype`【不上库】｜从需求文档/功能清单批量产出可点击静态 HTML 原型（多端）
- `flow-ue-ui-front-line-cy-idea-to-Tailwind-gui`【公开】｜想法→Tailwind 高保真原型
- `flow-ue-line-cy-proto-ds-hifi`【公开】｜原型+设计系统重建高保真（语义级流式重生成）
- `solo-ue-line-cy-lofi-prototype-rebuild-hifi-gui`【公开】｜低保真 HTML 升高保真（基底替换法）
- `solo-ue-line-cy-mockingbot-html`【公开】｜墨刀导出包转干净可编辑 HTML
- `solo-ue-line-cy-mockingbot-ar-flat`【公开】｜墨刀原型阿语 RTL+矩阵平铺版
- `solo-ue-line-X-page-variant-picker`【公开】｜构建一次性原型验证设计问题
- `solo-ue-line-cy-wiki-demo-gen`【私人】｜design-style-wiki 风格卡示例页生成

## ux 线（动效）
- `solo-ux-line-X-add-motion-design`【公开】｜动效设计约定（给设计约定，jk-motion-values 给精确值）
- `solo-ux-line-emil-motion-eng`【公开】｜emil 动效总纲（动画任务入口）
- `solo-ux-line-emil-ui-add-motion`【公开】｜界面动效构建（曲线/时长/属性）
- `solo-ux-line-emil-ui-review-motion`【公开】｜动效专家评审
- `solo-ux-line-emil-ui-remove-motion`【公开】｜动效减法审计（与 unslop 分工：这边专管动效减法）
- `solo-ux-line-emil-motion-choreograph`【公开】｜多元素动效编排
- `solo-ux-line-emil-motion-gestures`【公开】｜手势动效（1:1 跟手）
- `solo-ux-line-emil-motion-perf`【公开】｜动效性能修复（掉帧定位）
- `solo-ux-line-emil-expo-motion`【公开】｜RN/Expo 动效
- `solo-ux-line-emil-apple-motion`【公开】｜Apple 设计动效原则转 web 规范
- `solo-ux-line-jk-motion-values`【公开】｜动效精确值与配方
- `solo-ux-line-jk-text-review`【公开】｜界面文案审查（管写什么话术）

## ui 线（界面设计）
- `solo-ui-line-cy-design-occam-razor`【公开】｜奥卡姆剃刀（减法纪律+独立盲评，三个案例实战校准）
- `solo-ui-line-cy-design-system-extract`【公开】｜设计系统提取（照抄提取，三构造交付）
- `flow-line-cy-design-system-generator`【公开】｜设计系统共创生成（九段共创，从零配规范）
- `solo-ui-line-cy-gui-style-picker`【公开】｜风格选型比稿（骨架图集三选一）
- `solo-ui-line-cy-style-to-hifi-gui`【公开】｜风格提示词→高保真页面包
- `solo-ui-line-cy-ui-walkthrough`【公开】｜UI 走查体检（溢出/对比度/断图批量排查）
- `solo-ui-line-cy-amazing-vibe-design`【公开】｜不像 AI 默认模板的 UI 设计（cy 亲写）
- `flow-ui-line-cy-gui-editor-rebuild-new-style`【公开】｜编辑器版产物整套换风格重建（吃产物文件夹+风格提示词，先样章卡定调再全量重画）
- `solo-ui-line-X-unslop`【公开】｜去 AI 味精修（管线核心件，多处引用）
- `solo-ui-line-X-design-reference`【公开】｜设计参考检索
- `solo-ui-line-emil-extreme-data-audit`【公开】｜UI 极端数据审查（超长文本/空列表破版检查）
- `solo-ui-line-jk-deep-review`【公开】｜界面深度审查总编排（六轴汇总）
- `solo-ui-line-jk-detail-fix`【公开】｜细节修正精确值（嵌套圆角/光学对齐）
- `solo-ui-line-jk-font-style-review`【公开】｜字体样式审查（字阶/换行/标点）
- `solo-ui-line-jk-color-review`【公开】｜色彩审查（语义 token/对比度）
- `solo-ui-line-jk-layout-review`【公开】｜布局审查（分组/对齐/RTL 伸缩）
- `solo-ui-line-jk-accessibility-review`【公开】｜无障碍 WCAG 2.2 对照审查
- `solo-ui-line-matt-frontend-design`【公开】｜前端视觉设计指导（美学方向/排印）

## img 线（图像）
- `solo-img-line-cy-icon-provisioner`【公开】｜图标交付服务（检索/Iconify/生图兜底）
- `solo-img-line-cy-bailian-image-gen`【公开】｜百炼生图（qwen-image-3.0-pro，UI 插画一律用它）
- `solo-img-line-cy-gpt-image-rpa`【私人】｜公司 GPT 平台 RPA 生图（子代理执行）
- `solo-img-line-cy-lottie-json`【公开】｜Lottie/Bodymovin JSON 动画
- `solo-img-line-cy-idle-apng`【公开】｜静帧微动 APNG
- `solo-img-line-hucaidan-image-strategy`【公开】｜行业图片策略与复用建议

## front 线（前端）
- `solo-front-ui-line-X-web-design-eng`【公开】｜设计工程师出视觉 Web 产物
- `flow-front-ui-line-cy-img-to-code`【公开】｜截图高保真还原单页 HTML（可导入 Figma）
- `flow-front-ui-line-cy-design-pack-pipeline`【公开】｜效果图包转完整前端工程（十站流水线；含会话教案 jsonl）
- `flow-front-line-cy-prd-ui-gen`【公开】｜PRD→React 原型工程
- `flow-front-line-cy-prd-vue-gen`【公开】｜PRD→Vue3 原型工程
- `solo-front-line-emil-ui-lib-pick`【公开】｜UI 库选型（React/Next 工程专用）
- `solo-front-line-emil-mobile-native`【公开】｜移动端 web 原生感踩坑修复
- `solo-front-line-jk-states-machine`【公开】【手动】｜UI 状态机工作台（页面多状态扩展，全套静态图做完后补齐同页其他状态）

## 官网（ui-ux-front 复合线）
- `flow-ui-ux-front-line-nutlope-website-design`【公开】｜官网自动设计流水线（50 主题发牌+sloplint）

## tool 线（工具）
- `solo-tool-line-cy-dsh-session-read`【公开】｜DSH 会话归档读取检索（通用工具，读本地归档目录）
- `solo-tool-line-cy-cloudflare-deploy`【公开】｜Cloudflare Pages 发布引导
- `solo-tool-line-cy-skills-index`【公开】｜本索引（技能库台账，含可见性标记）
- `solo-tool-line-cy-wiki-card-gen`【私人】｜design-style-wiki 风格卡数据套件生成
- `solo-tool-line-matt-grilling`【公开】｜不留情面追问压力测试（grill 触发词）
- `solo-tool-line-matt-requirements-grill`【公开】｜严格需求挖掘（被 prototype-factory 依赖）
- `solo-tool-line-matt-grill-me`【公开】【手动】｜连环追问打磨方案
- `solo-tool-line-matt-grill-docs`【公开】【手动】｜追问+沉淀术语表/ADR
- `solo-tool-line-matt-batch-grill`【公开】【手动】｜决策树批量追问
- `solo-tool-line-matt-questionnaire`【公开】【手动】｜结构化问卷生成
- `solo-tool-line-daymade-photo-scanned-pdf`【不上库】｜文件照片转扫描件（透视矫正+noteshrink 提白+A4 PDF+整份核验；含合成手写签名管线）

## dev 线（工程）
- `solo-dev-line-X-code-verify`【公开】【手动】｜代码修改后验证闭环
- `solo-dev-line-X-prd-to-plan`【公开】【手动】｜PRD 拆实施计划
- `solo-dev-line-matt-code-review`【不上库】｜双轴代码审查（标准+规格）
- `solo-dev-line-matt-review-agent`【不上库】｜只读缺陷优先审查
- `solo-dev-line-matt-tdd`【不上库】｜测试驱动开发（红-绿循环）
- `solo-dev-line-matt-merge-resolve`【不上库】｜合并冲突解决
- `solo-dev-line-matt-domain-modeling`【不上库】｜领域模型构建（术语表/ADR）
- `solo-dev-line-matt-codebase-design`【不上库】｜深模块设计词汇
- `solo-dev-line-matt-diagnosing-bugs`【不上库】｜疑难 bug 诊断纪律
- `solo-dev-line-matt-implement`【不上库】【手动】｜按规格实现代码
- `solo-dev-line-matt-triage`【不上库】【手动】｜issue 分诊
- `solo-dev-line-matt-to-spec`【不上库】【手动】｜对话→规格说明书
- `solo-dev-line-matt-to-tickets`【不上库】【手动】｜计划→工单拆解
- `solo-dev-line-matt-wayfinder`【不上库】【手动】｜决策地图规划
- `solo-dev-line-matt-loop-me`【不上库】【手动】｜重复事务工作流规格
- `solo-dev-line-matt-wizard`【不上库】【手动】｜交互式 bash 向导脚本
- `solo-dev-line-matt-handoff`【不上库】【手动】｜会话交接文档
- `solo-dev-line-matt-claude-handoff`【不上库】【手动】｜后台代理交接
- `solo-dev-line-matt-arch-improve`【不上库】【手动】｜深模块重构机会扫描
- `solo-dev-line-matt-pocock-skills-setup`【不上库】【手动】｜工程技能约定配置
- `solo-dev-line-matt-ts-modules-setup`【不上库】【手动】｜TS 深模块约定配置

## test 线（测试）

来源：petrkindlmann/qa-skills（MIT，50 个 QA 技能，本线收编 4 个）
- `solo-test-line-pk-agentic-browser-testing`【公开】【手动】｜目标驱动智能体 E2E（自然语言目标→浏览器自主探索+断言，配 browser-use 用）
- `solo-test-line-pk-api-testing`【公开】【手动】｜REST/GraphQL 接口断言（Schema/鉴权/CRUD/错误码/分页，契约全覆盖）
- `solo-test-line-pk-database-testing`【公开】【手动】｜落库数据断言（完整性/迁移/约束/种子数据，支持 MySQL，配合 GUI/接口操作查库验证）
- `solo-test-line-pk-ai-test-generation`【公开】【手动】｜从需求/PRD 生成测试（需求提取→覆盖矩阵→场景→断言→测试代码分阶段流水线）

## brand 线（品牌与市场）

**海外 en 系（arnab 收编改造，市场边界：海外）**
- `solo-brand-line-arnab-brand-profile-setup-en`【公开】｜品牌档案建档总线（全 brand 线开工先读，写 .agents/brand-context.md）
- `solo-brand-line-arnab-brand-strategy-plan-en`【公开】｜品牌战略报告（问卷→12 节，主干出口）
- `solo-brand-line-arnab-brand-positioning-plan-en`【公开】｜品牌定位（品类三层/竞争地图/定位声明）
- `solo-brand-line-arnab-audience-persona-gen-en`【公开】｜受众画像（三层画像/persona/受众语言/反向定义）
- `solo-brand-line-arnab-brand-health-audit-en`【公开】｜品牌健康诊断（6 维评分卡 30 分制）
- `solo-brand-line-arnab-competitor-brand-scan-en`【公开】｜竞品品牌扫描（档案/坐标图，数据纪律内置）
- `solo-brand-line-arnab-brand-architecture-plan-en`【公开】｜多品牌架构（四模型/层级图/命名决策树）
- `solo-brand-line-arnab-rebrand-transition-plan-en`【公开】｜品牌重塑（资产审计/范围决策/过渡叙事）
- `solo-brand-line-arnab-brand-naming-gen-en`【公开】｜海外品牌命名（双模式/评分表/Top5）
- `solo-brand-line-arnab-brand-story-writer-en`【公开】｜品牌故事（长/短/一句话三版）
- `solo-brand-line-arnab-brand-manifesto-writer-en`【公开】｜品牌宣言（完整版+短版）
- `solo-brand-line-arnab-brand-voice-guide-en`【公开】｜语气规范（语气轴/词表/渠道调整）
- `solo-brand-line-arnab-brand-messaging-plan-en`【公开】｜信息架构（核心信息/tagline/证据库/禁说清单）
- `solo-brand-line-arnab-visual-identity-brief-en`【公开】｜视觉识别 brief（给设计师，非设计稿）
- `solo-brand-line-arnab-brand-guidelines-doc-en`【公开】｜品牌手册汇总（缺上游拒跑）
- `solo-brand-line-arnab-packaging-design-brief-en`【公开】｜包装设计 brief（按面层级/开箱五层）
- `solo-brand-line-arnab-brand-metric-framework-en`【公开】｜品牌度量体系（漏斗指标/记分卡/ROI 框架）
- `solo-brand-line-arnab-brand-partnership-plan-en`【公开】｜品牌联名合作（筛选评分/协议要点/保护条款）
- `solo-brand-line-arnab-ecom-growth-plan-en`【公开】｜DTC 电商增长方案（单位经济/渠道组合/复购）
- `solo-brand-line-arnab-edm-flow-plan-en`【公开】｜EDM 邮件营销（lead magnet/送达率/基准）
- `solo-brand-line-arnab-whatsapp-ops-plan-en`【公开】｜WhatsApp 私域（中东/东南亚 BSP/自动化 flow）
- `solo-brand-line-arnab-ugc-ops-plan-en`【公开】｜UGC 内容资产体系（评论系统/创作者项目/合规）
- `solo-brand-line-arnab-b2b-brand-plan-en`【公开】｜B2B 品牌营销（委员会映射/思想领导力/ABM）
- `solo-brand-line-arnab-meta-ads-plan-en`【公开】｜Meta(FB/IG) 投放方案（Pixel/受众/素材/扩量）
- `solo-brand-line-arnab-google-ads-plan-en`【公开】｜Google Ads 投放方案（Search/Shopping/PMax/出价）
- `solo-brand-line-arnab-kol-campaign-plan-en`【公开】｜海外 KOL 达人合作（分层报价/外联/brief/协议）
- `solo-brand-line-arnab-aso-optimizer-en`【公开】｜应用商店优化（关键词/截图/评分/A/B 测试）

**大陆 cn 系（cy 中文重写，规则层含广告法红线与案头/待验证纪律）**
- `solo-brand-line-cy-brand-strategy-plan-cn`【公开】｜中文品牌战略报告（18 题问卷→12 节，竞品待验证标注）
- `solo-brand-line-cy-brand-naming-gen-cn`【公开】｜中文品牌命名（八大方向/八项测试/商标类目表/显著性合规）
- `solo-brand-line-cy-brand-positioning-plan-cn`【公开】｜中文品牌定位（国内品类语境/定位声明中文句式）
- `solo-brand-line-cy-audience-persona-gen-cn`【公开】｜中文受众画像（国内平台生态/假设性引语强制标注）
- `solo-brand-line-cy-brand-health-audit-cn`【公开】｜中文品牌诊断（6 维评分卡/素材降级指令）
- `solo-brand-line-cy-brand-messaging-plan-cn`【公开】｜中文信息架构与广告语（广告法极限词自查必跑）
- `solo-brand-line-cy-brand-voice-guide-cn`【公开】｜中文语气规范（标点/称谓/网络语边界/五渠道调整）
- `solo-brand-line-cy-brand-story-writer-cn`【公开】｜中文品牌故事（三版中文字数口径/禁企业腔）

**总入口编排**
- `flow-brand-line-cy-brand-plan-pipeline`【公开】｜brand 域总入口（市场路由→建档→分发路由表→全案链→docx/pptx 成稿接力）

## plugin 类型（插件配套）
- `plugin-tool-bilibili`【不上库】｜B 站工具（search/video/subtitles/playurl）使用指南
- `plugin-web-bilibili`【不上库】｜B 站宿主服务配置与诊断

## 不上库的其他条目（存在但无 SKILL.md 或非技能）
- `hifi-editable-gui-ux-design`【不上库】｜已废弃空壳（flow-ux-ui-line-cy-hifi-design 曾用名残留）

## 私人技能处理方式（仓库侧）
【私人】标记的技能已写入 .gitignore，本地保留可用，永不进入 cy-skills 仓库：
`solo-img-line-cy-gpt-image-rpa`、`solo-tool-line-cy-wiki-card-gen`、`solo-ue-line-cy-wiki-demo-gen`

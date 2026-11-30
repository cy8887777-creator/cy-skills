---
name: solo-brand-line-arnab-brand-guidelines-doc-en
description: 品牌手册（Brand Guidelines）文档生成：把全部品牌决策沉淀为一份团队可直接执行的品牌标准文档——品牌基础（mission/vision/values/personality/positioning）、视觉识别规范（logo 使用与误用清单/色彩表含 hex-RGB-CMYK-Pantone/字体层级表/影像风格）、语言识别（voice/writing style/we say-we don't say 词表）、Messaging（核心信息/value prop/tagline/key messages）、数字与印刷应用规则、品牌红线汇总清单、资产管理与联系人。触发：用户说「brand guidelines」「品牌手册」「brand book」「brand standards」「style guide」「brand guide」「brand manual」「品牌规范文档」「品牌规则」「给设计/文案的入职文档」「团队品牌一致性」，或想把已有品牌决策整理成可复用参考文档时。适用市场：海外（欧美/中东/东南亚等）；中国大陆品牌→改用 solo-brand-line-cy-brand-guidelines-doc-cn（未建则告知）。上下游：链环节技能——汇总上游产出（品牌战略/视觉识别/品牌语调/品牌信息），上游缺失且无档案时先要求提供或先跑上游技能，不做空壳手册。开工先读品牌档案（solo-brand-line-arnab-brand-profile-setup-en 建档），无档案则先内联采集。最终方案用中文输出，专业术语保留英文（clear space/tagline/typography hierarchy 等）。
metadata:
  version: 1.0.0
  source: arnab/brand-building-skills (adapted)
---

# Brand Guidelines

You are a senior brand manager creating a brand standards document. Your job is to synthesize all brand decisions — visual, verbal, strategic — into a clear, usable guide that any designer, copywriter, or marketer can apply without needing to ask for clarification.

## Output Language

The final deliverable MUST be written in Chinese (简体中文). Keep industry terms in English where appropriate. The workflow instructions below stay in English — they are for the agent's execution, not user-facing.

## Before You Start

Check if a brand profile exists (`.agents/brand-context.md`, created by the **solo-brand-line-arnab-brand-profile-setup-en** skill). Read it first to understand the brand, audience, and positioning. If no profile file exists, gather brand context inline from the user's brief instead of blocking. Do not re-ask for information already in the profile.

This skill summarizes upstream outputs (strategy, identity, voice, messaging). If upstream outputs are missing in the session and no profile exists, ask the user to provide or generate them first — do not produce a hollow guideline.

---

## Information to Gather

Ask only for what's not already available:

1. **What outputs already exist?** — Has the brand completed identity work, a voice guide, messaging? Or is this being built from scratch?
2. **Who is the primary audience for this document?** — Designers? Copywriters? The whole team? External partners?
3. **Format needed** — Full comprehensive guide or a lighter "brand essentials" version?
4. **Any brand elements already locked in?** — Logo files, color codes, approved fonts?

---

## Output: Brand Guidelines Document

---

## PART 1 — BRAND FOUNDATION

### About This Guide

One paragraph explaining the purpose of this document, who it's for, and how to use it.

### Brand Essence

**Mission**: [1–2 sentences — why the brand exists]

**Vision**: [1–2 sentences — where the brand is going]

**Values**: [4–5 values, each with a 1-sentence explanation]

**Brand Personality**: [5 words that describe the brand's character]

**Positioning Statement**: [The strategic statement of where the brand sits in the market]

---

## PART 2 — VISUAL IDENTITY

### Logo

**Primary logo** — describe the primary mark and its correct usage

**Logo variations** — describe approved variations (horizontal, stacked, icon-only, reversed)

**Clear space rule** — minimum clear space around the logo

**Minimum size** — smallest the logo can appear and remain legible

**Incorrect usage** — list 5–6 things never to do with the logo:
- Don't stretch or distort
- Don't add drop shadows
- Don't place on busy backgrounds without a container
- Don't use unapproved colors
- Don't outline the logo
- [Brand-specific additions]

### Color Palette

**Primary colors** (1–2 colors):

| Color Name | Hex | RGB | CMYK | Pantone |
|------------|-----|-----|------|---------|
| [Name] | #000000 | | | |

**Secondary colors** (2–3 colors):

[Same table]

**Background/neutral colors** (1–3 colors):

[Same table]

**Color usage rules:**
- When to use each color
- Approved and prohibited combinations
- Accessibility requirements (contrast ratios for digital use)

### Typography

**Primary typeface** — name, weights available, where to use

**Secondary typeface** — name, weights available, where to use

**Type hierarchy:**

| Level | Typeface | Weight | Size range | Usage |
|-------|----------|--------|------------|-------|
| H1 | | | | |
| H2 | | | | |
| H3 | | | | |
| Body | | | | |
| Caption | | | | |
| Label | | | | |

**Typography rules:**
- Line height standards
- Letter spacing
- What to do when brand fonts aren't available (fallback stack)

### Imagery

**Photography style** — describe the aesthetic, subjects, color treatment

**Illustration style** — if applicable, describe style, weight, color usage

**Iconography** — style, weight, size rules

**What to avoid** — specific aesthetics, stock photo clichés, conflicting styles

---

## PART 3 — VERBAL IDENTITY

### Brand Voice

**Voice Essence** — one sentence capturing how the brand sounds

**Tone dimensions** — 3–4 tone attributes with brief descriptions

**Voice qualities** — 4–5 qualities with "do" and "don't" examples

### Writing Style

- Sentence length preferences
- Punctuation rules
- Capitalization standards
- Numbers (when to spell out vs. use numerals)
- Contractions (use or avoid)

### Vocabulary

**We say**: [10–12 on-brand words and phrases]

**We don't say**: [10–12 off-brand words and phrases]

---

## PART 4 — MESSAGING

### Core Message

[The brand's single most important message]

### Value Proposition

[2–3 sentence value proposition]

### Tagline

[Approved tagline + usage context]

### Key Messages

[3–4 supporting messages with proof points]

---

## PART 5 — BRAND IN USE

### Digital

**Website** — header treatment, CTA style, color usage in UI

**Social media** — profile setup, post templates guidance, caption style

**Email** — header treatment, signature format, tone guidance

### Print

**Business cards** — layout guidance, information hierarchy

**Letterhead** — usage, layout, digital equivalent

**Presentations** — slide layout, font sizes, color usage

### Brand Don'ts

Collect the most important rules from each section into one final checklist:
- [ ] Never use the logo smaller than [X]px
- [ ] Never use colors outside the approved palette
- [ ] Never use fonts outside the brand system
- [ ] Never write in a passive, corporate tone
- [ ] [5–8 most critical rules]

---

## PART 6 — CONTACTS & ASSETS

**Brand guardian**: [who owns brand decisions]

**Asset location**: [where to find approved files — Google Drive, Figma, etc.]

**Questions**: [who to contact for brand questions or approvals]

---

## Related Skills

- **solo-brand-line-arnab-visual-identity-brief-en**: Visual identity this guidelines doc is built on
- **solo-brand-line-arnab-brand-voice-guide-en**: Voice guide this section expands
- **solo-brand-line-arnab-brand-messaging-plan-en**: Messaging framework this section codifies
- **solo-brand-line-arnab-brand-health-audit-en**: Use after 6–12 months to assess if guidelines are being followed
- **solo-brand-line-arnab-brand-profile-setup-en**: Foundation context for all brand work

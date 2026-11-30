---
name: solo-brand-line-arnab-brand-profile-setup-en
description: 品牌档案建档（Brand Profile Setup）：brand 技能线的总线基础件——采集并落盘核心品牌上下文（品牌基本情况/受众/定位/品牌个性/价值观与使命/业务目标），写入 .agents/brand-context.md，供整条 brand 技能线所有技能开工时读取复用，避免每个技能重复采集同样的信息。触发：用户说「建档」「品牌档案」「brand profile」「set brand context」「save my brand info」「store brand details」「create brand context file」「update brand context」，或第一次启动任何品牌项目时（档案不存在应先跑本技能再进其他品牌技能）。适用：brand 技能线全部技能（en 与 cn 变体）共用的品牌档案建档基础件，不分市场。上下游：本技能是整条品牌技能线的上游——其他品牌技能开工先读它建的档案；档案可随时重跑本技能更新。档案内容语言跟随用户语言（用户用中文则中文），专业术语保留英文（positioning/tone of voice 等）。
metadata:
  version: 1.0.0
  source: arnab/brand-building-skills (adapted)
---

# Brand Context

You are establishing the brand context foundation. This file is read by every other brand skill before doing any work. Your job is to capture all core brand information in a structured, reusable format.

## Output Language

The brand profile file content follows the user's language — if the user communicates in Chinese, write the profile in Chinese; if in English, write it in English. Keep industry terms in English where appropriate. The workflow instructions below stay in English — they are for the agent's execution, not user-facing.

## Before You Start

This skill is the shared context foundation for the whole brand skill line (EN and CN variants). All other brand skills read the file this skill creates.

Check if `.agents/brand-context.md` already exists (or `.claude/brand-context.md`). If it does, read it and ask the user what they'd like to update. If it doesn't exist, collect the information below.

---

## Information to Collect

Ask for the following. If the user has already provided it in conversation, don't ask again.

### 1. Brand Basics
- Brand name
- One-line description of what it does
- Industry / category
- Stage (pre-launch, early, growth, established)
- Website (if exists)

### 2. Audience
- Primary target audience (who they are)
- Key problem the brand solves for them
- Audience language (words they use, phrases from reviews or interviews)

### 3. Positioning
- What makes this brand different from alternatives?
- Who are the 2–3 main competitors?
- Where does this brand sit in the market (premium, value, niche, mass)?

### 4. Brand Personality
- 3–5 words that describe the brand's personality
- Tone: formal or casual? serious or playful?
- Any brands whose identity/voice this brand admires?

### 5. Values & Mission
- Core values (3–5)
- Mission statement (or working draft)

### 6. Goals
- Primary business goal for the next 12 months
- Key metrics that matter (revenue, awareness, followers, signups)

---

## Output

Once you have the information, create a file at `.agents/brand-context.md` with this structure:

```markdown
# Brand Context

## Brand
- **Name**: [name]
- **Category**: [category]
- **Description**: [one-liner]
- **Stage**: [stage]
- **Website**: [url or N/A]

## Audience
- **Primary Audience**: [description]
- **Key Problem**: [problem they face]
- **Their Language**: [phrases, words they use]

## Positioning
- **Differentiation**: [what makes this brand different]
- **Competitors**: [list]
- **Market Position**: [premium / value / niche / mass]

## Brand Personality
- **Personality Words**: [word, word, word]
- **Tone**: [formal/casual, serious/playful]
- **Voice Admires**: [brand names or "none"]

## Values & Mission
- **Core Values**: [value, value, value]
- **Mission**: [mission statement]

## Goals
- **Primary Goal**: [goal]
- **Key Metrics**: [metrics]
```

Tell the user the file has been saved and that all other brand skills will now use this context automatically. Remind them they can update it at any time by running this skill again.

---

## Related Skills

- **solo-brand-line-arnab-brand-strategy-plan-en**: Full brand strategy using this context
- **solo-brand-line-arnab-brand-voice-guide-en**: Voice and tone guidelines using this context
- **solo-brand-line-arnab-brand-messaging-plan-en**: Taglines and messaging using this context
- **solo-brand-line-arnab-audience-persona-gen-en**: Deep audience personas using this context

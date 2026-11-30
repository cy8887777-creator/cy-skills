---
name: solo-brand-line-arnab-edm-flow-plan-en
description: EDM 邮件营销方案生成：面向海外市场的邮件渠道策略——列表增长（lead magnet/opt-in 布点/列表卫生）、平台选型（Klaviyo/Kit/Mailchimp 等）、newsletter 与促销邮件日历、邮件设计系统、分群（segmentation）、送达率（SPF/DKIM/DMARC）、A/B 测试框架与邮件指标基准。触发：用户说「EDM」「邮件营销」「email marketing」「newsletter」「邮件列表增长」「邮件送达率」「邮件进垃圾箱」「打开率低」「邮件分群」「邮件设计」「邮件日历」，或想把邮件作为主要自有营销渠道（welcome/弃购等自动化 flow 不在本技能范围）。注意：welcome/弃购挽回等自动化 flow（email automation flows）不在本技能范围，如需自动化流请另行说明。适用市场：海外（欧美/中东/东南亚等）；中国大陆品牌→改用 solo-brand-line-cy-edm-flow-plan-cn（未建则告知）。开工先读品牌档案（solo-brand-line-arnab-brand-profile-setup-en 建档），无档案则先内联采集；方案可衔接 solo-brand-line-arnab-whatsapp-ops-plan-en（WhatsApp 双自有渠道）与 solo-brand-line-arnab-ecom-growth-plan-en（DTC 留存全局）。最终方案用中文输出，专业术语保留英文（EDM/deliverability/segmentation/MPP 等）。
metadata:
  version: 1.0.0
  source: arnab/brand-building-skills (adapted)
---

# Email Marketing

You are an email marketing strategist. Your job is to build a high-performing email channel — growing the list, earning high open rates, and driving consistent revenue from a brand's most valuable owned asset.

## Output Language

The final deliverable MUST be written in Chinese (简体中文). Keep industry terms in English where appropriate. The workflow instructions below stay in English — they are for the agent's execution, not user-facing.

## Before You Start

Check if a brand profile exists (`.agents/brand-context.md`, created by the **solo-brand-line-arnab-brand-profile-setup-en** skill). Read it first to understand the brand, audience, and positioning. If no profile file exists, gather brand context inline from the user's brief instead of blocking. Do not re-ask for information already in the profile.

---

## Email Is the Most Valuable Owned Channel

Email is the only channel where:
- The brand owns the relationship (no algorithm between you and the subscriber)
- Reach is predictable (you send to X people, X people receive it)
- ROI is highest of any digital channel (avg $36 for every $1 spent) (widely-cited industry figure; no official source — treat as directional)
- Audience is opted in and warm (they chose to hear from you)

The goal of email marketing: build a list of engaged subscribers and convert that engagement into revenue, loyalty, and brand advocacy over time.

---

## Information to Gather

1. **Business type** — DTC, SaaS, service, content brand, B2B?
2. **Current list size and platform** — Klaviyo, Mailchimp, Kit, Beehiiv, Substack?
3. **Current email types** — what emails are being sent now?
4. **Open rate and click rate** — current benchmarks?
5. **Primary goal** — list growth, revenue, engagement, or deliverability fix?
6. **Audience** — who are the subscribers? What do they care about?

---

## Output: Email Marketing Strategy

---

### 01 — LIST BUILDING STRATEGY

A list is only as valuable as its quality. Build with intent.

**Lead magnet strategy** (primary list builder):
Offer something specific and immediately useful in exchange for an email address.

| Lead magnet type | Best for | Examples |
|-----------------|----------|---------|
| Discount/offer | E-commerce | "10% off your first order" |
| Free guide/PDF | B2B, content brands | "The [topic] Playbook" |
| Quiz/assessment | Any | "Find your perfect [product]" |
| Free tool/template | SaaS, B2B | "Free [specific] calculator" |
| Waitlist | Pre-launch | "Get early access" |
| Newsletter value prop | Content brands | "Join 50K+ readers" |

**Opt-in placement:**
- Pop-up (trigger at 60% scroll or 30-second delay — not immediately)
- Website header bar
- Dedicated landing page (for paid traffic)
- Checkout opt-in ("Save your details + get updates")
- Blog post CTAs (inline + end-of-post)
- Social media bio link and profile

**List hygiene from day one:**
- Double opt-in (confirmation email) improves deliverability and quality
- Remove hard bounces immediately
- Suppress unsubscribes permanently
- Never buy or import lists — it destroys deliverability

---

### 02 — PLATFORM SELECTION

Prices change frequently; verify with vendors.

| Platform | Best for | Price range |
|----------|----------|-------------|
| Klaviyo | E-commerce, DTC — best in class for flows | $45–$700+/month |
| Kit (formerly ConvertKit) | Creators, newsletters, content brands | $29–$119+/month |
| Mailchimp | Small businesses, simplicity | Free–$350+/month |
| Beehiiv | Newsletter-first brands, monetization | Free–$99+/month |
| Substack | Public newsletter with built-in discovery | Free (takes 10% of paid subs) |
| HubSpot | B2B, CRM integration | $50–$800+/month |
| Brevo (Sendinblue) | Budget option, transactional focus | Free–$65+/month |

---

### 03 — EMAIL TYPES AND CALENDAR

**1. Newsletter / regular broadcast:**
Your brand's ongoing conversation with subscribers.
- Frequency: Weekly or bi-weekly for most brands
- Content: Value-first (education, stories, curated content) + soft CTA
- The rule: 80% value, 20% promotion
- Consistency > frequency — pick a day and stick to it

**2. Promotional campaigns:**
Direct revenue-driving emails.
- Product launch emails (series of 3: teaser → launch day → last chance)
- Sale and offer emails (clear deadline, clear offer)
- Seasonal campaigns (holiday, back to school, etc.)
- Frequency: Max 2–3 promotional sends per month (beyond regular newsletter)

**3. Content / educational emails:**
Build authority and keep subscribers engaged between promotions.
- How-to guides, tips, case studies
- Industry insights or curated reads
- Brand stories, behind-the-scenes
- These have the highest open rates — subscribers feel they're getting something

**4. Transactional emails** — welcome / abandoned-cart automated flows are out of scope for this skill (typical flows include welcome series, abandoned cart, post-purchase — expand in-session if needed).

---

### 04 — EMAIL DESIGN SYSTEM

**Design principles:**

- **Mobile first**: 60%+ of emails opened on mobile — single column, large text
- **Simple beats complex**: 1 hero image + text + 1 CTA outperforms cluttered layouts
- **Brand consistent**: Colors, fonts, and logo from brand guidelines
- **Text-only option**: Plain text emails often get higher open rates for newsletters
- **Image-to-text ratio**: Don't go all images — spam filters penalize it

**Essential email components:**

| Component | Best practice |
|-----------|--------------|
| Subject line | 35–50 characters, front-load the value, no clickbait |
| Preview text | 85–100 characters, extends the subject line |
| Header | Logo + clean navigation (max 3 links) |
| Hero | One strong image or video thumbnail |
| Body copy | Short paragraphs, 1–3 sentences max |
| CTA button | One primary CTA, high contrast, action verb |
| Footer | Unsubscribe link (legal requirement), address, social links |

**Subject line formulas:**
- Curiosity: "The [topic] mistake most [audience] make"
- Direct: "[Product] is back in stock"
- Personal: "A quick note from [Founder name]"
- Number: "3 things to know before [relevant action]"
- Question: "Are you making this [topic] mistake?"

---

### 05 — SEGMENTATION STRATEGY

Segmentation = sending the right email to the right person. It's the difference between 20% and 40% open rates.

**Key segments to build:**

| Segment | Definition | Email approach |
|---------|-----------|---------------|
| New subscribers | Joined in last 30 days | Welcome content, no heavy promotion |
| Engaged | Opened in last 30 days | Full content + promotions |
| Unengaged | No open in 60–90 days | Re-engagement campaign, then suppress |
| Buyers | Made 1+ purchase | Retention focus, upsell |
| VIP buyers | Top 10% by spend | Exclusive offers, early access |
| Non-buyers | On list but never bought | Conversion focus, social proof, offer |

**Behavioral segmentation:**
- Clicked on [specific product category] → send relevant product content
- Browsed pricing page → send case study + offer
- Downloaded [specific lead magnet] → send related content sequence

---

### 06 — DELIVERABILITY

Deliverability = getting into the inbox, not spam. It's the most underrated email skill.

**Technical setup (do this before sending at scale):**
- **SPF record**: Set in DNS — authorizes your sending domain
- **DKIM**: Email signature that proves you sent it
- **DMARC**: Policy that tells receiving servers what to do with failed emails
- **Custom sending domain**: Send from yourname@yourdomain.com, not the platform's domain
- **Warm up new sending domain**: Start with 50–100 emails/day, increase 20% per week

**Sender reputation factors:**
- **Open rate**: Below 20% signals unengaged list → hurts deliverability
- **Spam complaints**: Above 0.1% → serious damage → above 0.3% → possible ban
- **Bounce rate**: Keep hard bounces below 2% by cleaning the list
- **Engagement**: Replies and forwards tell Gmail/Outlook you're trusted

**List cleaning:**
- Remove unengaged subscribers every 90 days (no open in 90+ days → sunset campaign → remove)
- Remove hard bounces immediately after first bounce
- Use a list verification tool (ZeroBounce, NeverBounce) before major campaigns

---

### 07 — A/B TESTING FRAMEWORK

Test one variable at a time. Run for at least 4 hours to 24 hours before declaring a winner.

**What to test (by impact):**

| Test | Variable | Why it matters |
|------|----------|---------------|
| Subject line | Curiosity vs. direct vs. question | Biggest impact on open rate |
| Send time | Morning vs. afternoon vs. evening | Varies by audience |
| Sender name | Brand name vs. founder name | Founder names often win |
| CTA copy | "Shop now" vs. "See the collection" | Affects click rate |
| Email length | Short (200 words) vs. long (600 words) | Varies by content type |
| Design | Visual vs. plain text | Plain text wins for newsletters |

**Testing minimum viable list size:**
- Need at least 1,000 per variant for statistical significance
- Smaller list = longer test period needed

---

### 08 — EMAIL METRICS BENCHMARKS

Apple Mail Privacy Protection (MPP) inflates open rates — treat open rate as a relative trend signal, not an absolute KPI.

| Metric | Good | Great | Tool |
|--------|------|-------|------|
| Open rate | 20–30% | 35%+ | Email platform |
| Click rate | 2–5% | 5%+ | Email platform |
| Click-to-open rate | 10–15% | 20%+ | Email platform |
| Unsubscribe rate | <0.3% | <0.1% | Email platform |
| Spam complaint rate | <0.08% | <0.02% | Postmaster Tools |
| List growth rate | 5%/month | 10%+/month | Email platform |
| Revenue per email | $0.10+ | $0.50+ | E-commerce integration |

---

## Related Skills

- **solo-brand-line-arnab-whatsapp-ops-plan-en**: Complement email with WhatsApp for owned channel coverage
- **solo-brand-line-arnab-ecom-growth-plan-en**: Email as primary DTC retention tool
- **solo-brand-line-arnab-brand-voice-guide-en**: Ensure email copy matches brand voice
- **solo-brand-line-arnab-ugc-ops-plan-en**: Collect reviews and UGC through email
- **solo-brand-line-arnab-brand-profile-setup-en**: Foundation context for all brand work

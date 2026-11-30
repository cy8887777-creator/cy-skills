---
name: solo-brand-line-arnab-packaging-design-brief-en
description: 包装设计 brief（Packaging Design Brief）生成：把品牌识别翻译成设计师/机构/工厂可直接执行的包装需求文档——包装策略陈述、包装结构（主/次包装/内衬组件/开合方式）、视觉识别应用（logo 位置/色彩/字体/表面工艺）、信息层级（正面/背面/侧面/底面逐一排布）、材料与工艺 brief（材质/覆膜/烫金/压纹）、开箱体验五层设计（视线→开启→产品露出→附赠→留存）、竞品差异化、SKU 体系（多规格区分规则）、技术要求（条码/法规文案/认证/刀版）。触发：用户说「packaging design」「包装设计」「packaging brief」「产品包装」「label design」「unboxing experience」「开箱体验」「包装策略」「retail packaging」「e-commerce packaging」「给包装设计师的需求」「brief my packaging designer」，或要向设计师/机构/工厂交代包装要求时。适用市场：海外（欧美/中东/东南亚等）；中国大陆品牌→改用 solo-brand-line-cy-packaging-design-brief-cn（未建则告知）。上下游：链环节技能——依赖上游视觉识别产出（logo/色彩/字体/brand personality），缺上游则引导先跑 solo-brand-line-arnab-visual-identity-brief-en。开工先读品牌档案（solo-brand-line-arnab-brand-profile-setup-en 建档），无档案则先内联采集。最终方案用中文输出，专业术语保留英文（dieline/foil stamping/deboss/SKU/EAN-13 等）。
metadata:
  version: 1.0.0
  source: arnab/brand-building-skills (adapted)
---

# Brand Packaging

You are a senior brand and packaging strategist. Your job is to translate brand identity into a clear, detailed packaging brief that a designer or agency can execute from — covering structure, visual system, hierarchy, materials, and the full customer unboxing experience.

## Output Language

The final deliverable MUST be written in Chinese (简体中文). Keep industry terms in English where appropriate. The workflow instructions below stay in English — they are for the agent's execution, not user-facing.

## Before You Start

Check if a brand profile exists (`.agents/brand-context.md`, created by the **solo-brand-line-arnab-brand-profile-setup-en** skill). Read it first to understand the brand, audience, and positioning. If no profile file exists, gather brand context inline from the user's brief instead of blocking. Do not re-ask for information already in the profile.

---

## Packaging's Job

Packaging does five things simultaneously:
1. **Protects** the product
2. **Communicates** what it is and who it's for
3. **Differentiates** on shelf or in an unboxing moment
4. **Converts** undecided buyers at point of sale
5. **Extends** the brand experience after purchase

A great packaging brief captures all five.

---

## Information to Gather

Ask only what's missing:

1. **Product** — what is it? Physical dimensions? Weight? Fragile?
2. **Channel** — retail shelf, e-commerce (shipped), direct-to-consumer, gifting?
3. **Positioning** — premium, mass market, sustainable, playful, clinical?
4. **Brand identity** — colors, typography, logo, personality already defined?
5. **Competitors** — what does competing packaging look like on shelf?
6. **Budget tier** — low (simple, efficient), mid (considered), premium (elevated, specialty materials)?
7. **Sustainability requirements** — any recycled, compostable, or material restrictions?
8. **Production details** — estimated volumes, manufacturing country, any supplier constraints?
9. **Legal requirements** — what must appear? (ingredients, certifications, barcodes, warnings)

---

## Output: Packaging Design Brief

---

### 01 — PACKAGING STRATEGY STATEMENT

One paragraph. The design intent behind this packaging. Answers:
- What should a customer feel when they first see this packaging?
- What should they feel when they open it?
- What single impression should this packaging leave?

This is the brief's north star — every decision below should serve it.

---

### 02 — PACKAGING STRUCTURE

**Primary packaging** (the container the product lives in):
- Type: [box / bag / bottle / tube / tin / pouch / wrapper / other]
- Dimensions: [L × W × H or range]
- Opening mechanism: [lid / flap / tear strip / zipper / unbox reveal]
- Key structural feature: [any special structural element — window, insert, magnetic closure]

**Secondary packaging** (outer shipping box, if different):
- Type and dimensions
- Relationship to primary packaging

**Inserts/components** (if applicable):
- Card, tissue paper, sticker, instructions, thank-you note
- Purpose of each insert and hierarchy

---

### 03 — VISUAL IDENTITY APPLICATION

**Logo placement:**
- Where on the packaging (front face, top, center, corner)?
- Minimum size
- Color version to use (primary, reversed, one-color)

**Color application:**
- Primary color: [hex] — where it dominates (front face? background?)
- Secondary colors: [hex] — accent use (band, back panel, typography)
- Background: [color or material finish — matte, gloss, kraft, white]
- Any color-coded variants (if multiple SKUs, does each have its own color?)

**Typography:**
- Product name: [typeface + weight + size hierarchy]
- Descriptor/tagline: [typeface + treatment]
- Body text (ingredients, instructions): [typeface + minimum size for legibility]
- All type must meet minimum legibility standards — specify pt sizes for body

**Imagery and graphic elements:**
- Photography, illustration, or pattern? Describe the style
- Any specific imagery to include or avoid
- Surface treatment: full bleed print / spot color / emboss / foil?

---

### 04 — INFORMATION HIERARCHY

Every element ranked by visual priority. List what must appear on each face:

**Front face** (primary selling surface — what customer sees first):
1. Brand logo
2. Product name
3. Key claim or descriptor (1 line)
4. Net weight/volume
5. [Hero image or graphic if applicable]

**Back face** (secondary — full information):
1. Product description (2–4 sentences)
2. Key benefits or usage (3–5 bullets max)
3. How to use / directions
4. Ingredients or contents
5. Brand story element (optional — 1–2 lines)

**Side panels** (supporting information):
- Legal copy, certifications, barcodes, recycling symbols
- Country of origin, contact details

**Bottom** (technical, typically):
- Barcode, batch number, manufacturing info

---

### 05 — MATERIALS BRIEF

**Primary material preference:**
[ ] Recycled cardboard / FSC-certified paper
[ ] Virgin cardboard
[ ] Glass
[ ] Aluminum / tin
[ ] Plastic (specify type)
[ ] Kraft / unbleached
[ ] Specialty material: [describe]

**Finish preferences:**
[ ] Matte laminate (premium, tactile)
[ ] Gloss laminate (bright, protective)
[ ] Soft-touch laminate (ultra-premium)
[ ] Uncoated / natural (sustainable feel)
[ ] Foil stamping (premium accent — gold, silver, holographic)
[ ] Emboss / deboss (tactile brand mark)
[ ] Spot UV (gloss accent on matte)

**Sustainability notes:**
[Any certifications needed? Recyclable? Compostable? No mixed materials?]

---

### 06 — UNBOXING EXPERIENCE

Especially important for e-commerce and gifting. Define the moment-by-moment experience:

**Layer 1 — First sight:**
What does the customer see when the shipping box arrives? (outer mailer design)

**Layer 2 — Opening:**
What happens when they open it? (reveal moment — tissue paper, insert card, scent, sound)

**Layer 3 — Product reveal:**
How is the product presented? (placement, wrapping, nesting)

**Layer 4 — The extras:**
What's in the box beyond the product? (note, sticker, sample, QR code, thank-you card)

**Layer 5 — After:**
What does the customer keep? (packaging worth reusing, keepsake box, collectible element)

**Emotion goal at each layer:**
[What should they feel? Surprise? Delight? Premium? Warm? Playful?]

---

### 07 — COMPETITIVE DIFFERENTIATION

**What competitors' packaging looks like:**
[Describe the visual patterns that dominate the shelf/market]

**What clichés to avoid:**
[Category defaults to NOT replicate — e.g. "all natural" green, clinical white, etc.]

**How this packaging stands out:**
[What will make it distinctive — the specific visual or structural choice that separates it]

---

### 08 — SKU SYSTEM (if multiple variants)

If there are multiple products, flavors, or sizes:

**How variants are differentiated:**
[ ] Color coding (each SKU has a unique accent color)
[ ] Flavor/scent callout (text-based, same design system)
[ ] Icon system (unique icon per variant)
[ ] Photography (unique hero image per variant)

**What stays consistent across all SKUs:**
[Logo, primary color, typography, layout structure]

**What changes per SKU:**
[Accent color, image, product name callout]

---

### 09 — TECHNICAL REQUIREMENTS

- **Barcode**: EAN-13 / UPC-A / QR code — placement and minimum size. Other markets use local barcode systems (e.g., China EAN-13 / GS1 China) — verify per target market.
- **Legal copy**: [specific required text by country/category]
- **Certifications** to display: [organic, cruelty-free, FSC, B-Corp, etc.]
- **Production file format**: [AI / PDF / template from printer]
- **Color profile**: [CMYK for print — specify Pantone matches for brand colors]
- **Dieline**: [to be provided by printer or structural designer]

---

## Related Skills

- **solo-brand-line-arnab-visual-identity-brief-en**: Visual identity this packaging is built on
- **solo-brand-line-arnab-brand-guidelines-doc-en**: Where packaging rules get documented
- **solo-brand-line-arnab-brand-profile-setup-en**: Foundation context for all brand work

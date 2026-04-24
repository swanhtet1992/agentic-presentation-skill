# Generic Design System Theme

A dual-tone corporate design system with two sub-themes: **Theme A** (light, earnings/quarterly) and **Theme B** (dark navy, investor day/strategic). Flat design, no shadows, no emoji, no italics. Baseline visual language for all rendered slides.

## When to use

- **Theme A (light):** Quarterly updates, earnings, operational reviews, board materials
- **Theme B (dark navy):** Investor days, strategy presentations, vision decks, fundraising
- **Mixed:** Alternate A/B per section for visual rhythm (e.g., B for section breaks, A for content)

Default to Theme A for `full-deck` and `exec-brief`. Default to Theme B for `pitch-deck` and `fundraising`.

---

## 1. CSS Variables (Design Tokens)

Include `design-system-assets/colors_and_type.css` for the full token set. Key tokens:

```css
:root {
  /* Theme A — Light */
  --generic-a-bg:              #F2F2F2;
  --generic-a-surface:         #FFFFFF;
  --generic-a-text:            #3E3E3E;
  --generic-a-text-secondary:  #737373;
  --generic-a-divider:         #DDDDDD;
  --generic-a-accent:          #CC0000;
  --generic-a-accent-light:    #DCB2B2;

  /* Theme B — Dark Navy */
  --generic-b-bg:              #0C315E;
  --generic-b-bg-gradient:     #044386;
  --generic-b-card:            #073261;
  --generic-b-card-light:      #0D4A8A;
  --generic-b-text:            #FFFFFF;
  --generic-b-text-accent:     #AFCDEE;
  --generic-b-text-label:      #7EB8E8;
  --generic-b-divider:         rgba(175, 205, 238, 0.6);
  --generic-b-up:              #AFCDEE;   /* positive / tailwind */
  --generic-b-down:            #E8A598;   /* negative / headwind */

  /* Shared */
  --generic-red:               #CC0000;
  --generic-font-family: 'Nunito Sans', system-ui, sans-serif;
}
```

### Mapping to RevealJS variables

When generating RevealJS HTML, map tokens based on active sub-theme:

**Theme A slides:**
```css
section.theme-a {
  --bg-primary: #F2F2F2;
  --bg-secondary: #FFFFFF;
  --text-primary: #3E3E3E;
  --text-secondary: #737373;
  --accent-1: #CC0000;
  --accent-2: #DCB2B2;
}
```

**Theme B slides:**
```css
section.theme-b {
  --bg-primary: #0C315E;
  --text-primary: #FFFFFF;
  --text-secondary: #AFCDEE;
  --accent-1: #7EB8E8;
  --accent-2: #AFCDEE;
  --accent-3: #E8A598;
}
```

Theme B background uses `radial-gradient(ellipse at 30% 20%, #044386 0%, #0C315E 70%)` via `data-background-gradient`.

---

## 2. Typography

**Single font family:** Nunito Sans at three weights.

```css
.reveal {
  font-family: 'Nunito Sans', system-ui, sans-serif;
}
```

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;700;900&display=swap" rel="stylesheet">
```

### Type scale

| Role | Size | Weight | Usage |
|------|------|--------|-------|
| KPI / hero stat | 64pt (~5.3rem) | 900 (black) | One dramatic number per slide |
| H1 | 40pt (~3.3rem) | 900 (black) | Slide title / assertion headline |
| H2 | 28pt (~2.3rem) | 700 (bold) | Sub-heading |
| Column head | 18pt (~1.5rem) | 700 | Table / grid headers |
| Body | 16pt (~1.3rem) | 400 | Paragraphs, descriptions |
| Label | 14pt (~1.17rem) | 700 + uppercase + 0.08em tracking | Category tags, section labels |
| Footnote | 10pt | 400 | Source citations |
| Footer | 9pt | 400 | Legal, page numbers |

### Typography rules

- **No italics.** Use bold (700) for emphasis within body text. Use the label class for category markers.
- **Two-tier headings:** Label (uppercase, accent color, small) above H1 (black weight, large). This is the primary headline pattern.
- **KPI as hero:** Large numbers (900 weight, 64pt+) are the centerpiece of stat slides, never buried in body text.
- **Selective bold:** In body text, bold only the key phrase that carries the insight. "Up **9.3%** year over year" not "**Up 9.3% year over year**".

---

## 3. Content Rules

### Must follow

- **No emoji.** Ever. Use Unicode glyphs instead: ▶ (bullet), ✓ (check/positive), × (negative), ▲ (up), ▼ (down), → (arrow), ● (dot).
- **No italics.** Bold only for emphasis.
- **No shadows.** Flat design throughout.
- **No gradients on elements.** Only exception: Theme B body background radial gradient.
- **Accent bars:** 40-56px wide, 3-4px tall, in accent color. Placed below labels or between KPI and description.
- **Footer on every slide:** Page number (900 weight) + legal text + logo. Theme A: red top-border. Theme B: subtle dotted border.

### Should follow (baseline, not strict)

- Limit to 2-3 accent colors per slide
- Prefer data over adjectives
- One concept per slide
- Headlines as assertions, not topics
- Cards with 12-14px border-radius

---

## 4. Slide Templates (10 types)

Reference HTML templates in `design-system-assets/templates/`. These define the baseline layouts.

### Template 01 — Title (Theme A, light)
- Red label (uppercase) + accent bar + 76px H1 + subtitle + date
- Heart watermark top-right at 12% opacity
- Red-bordered footer with page number + logo

### Template 02 — Title (Theme B, dark navy)
- Blue label + accent bar + 84px H1 + subtitle
- Heart outline motifs as background decoration
- Dotted-border footer

### Template 03 — Section Divider (Theme B)
- Section number + category label (uppercase, blue)
- 88px H1 headline
- Speaker name and role
- Heart outline decorations

### Template 04 — KPI Grid (Theme A)
- Label + H1 + lead paragraph
- 3-column grid, each: small context label + 84px KPI number + accent bar + description
- Heart watermark background

### Template 05 — Table + Narrative (Theme A)
- Two-column layout: financial table (left) + narrative highlights panel (right)
- Table with column headers, dividers, bold key rows
- Right panel has heading + bullet list + heart logo

### Template 06 — Card Grid (Theme B)
- Label + H1 + lead
- 2x3 grid of cards: alternating dark (#073261) and medium (#0D4A8A) backgrounds
- Each card: title + 44px stat number + small description
- 14px border-radius

### Template 07 — Quote (Theme B)
- Large heart mark (left, decorative)
- 54px bold quote text (right)
- Attribution line below
- Heart outline background decorations

### Template 08 — Outlook / Dual List (Theme B)
- Two columns: tailwinds (left, ✓ markers in blue) + headwinds (right, x markers in salmon #E8A598)
- Items in accent text color

### Template 09 — Sidebar Navigation (Theme B)
- Left sidebar: 4 stacked vertical tabs, active tab has ▶ indicator
- Right: dotted-border content area with heading + bullet list + optional CTA
- Good for multi-topic summary or agenda

### Template 10 — Stat Strip (Theme A)
- Full-width horizontal divider
- 3-column stat row below: 76px numbers + accent bars + descriptions
- Clean, minimal — works as supporting data after a narrative slide

---

## 5. Slide Type Mapping

Map design stage slide types to Generic templates:

| Design stage type | Generic template | Sub-theme |
|---|---|---|
| Title slide | Template 01 or 02 | A (earnings), B (strategic) |
| Section break | Template 03 | B |
| Hero stat | Template 04 (single KPI from grid) | A |
| Assertion (impact text) | Template 01 pattern (label + H1) | A or B |
| Assertion + Evidence | Template 05 pattern (two-column) | A |
| Card grid | Template 06 | B |
| Timeline / Phases | Template 09 pattern (sidebar nav) | B |
| Comparison (A vs B) | Template 08 (dual list) | B |
| Quote | Template 07 | B |
| Stat cluster | Template 04 (full KPI grid) or 10 (stat strip) | A |
| Closing / CTA | Template 02 pattern (dark title) | B |

---

## 6. Section Color Rotation

Alternate sub-themes for visual rhythm:

| Section | Sub-theme | Background |
|---------|-----------|------------|
| Title | A or B (match mode default) | `#F2F2F2` or navy gradient |
| Problem / Context | B | Navy gradient |
| Data / Evidence | A | `#F2F2F2` |
| Solution / Vision | B | Navy gradient |
| Proof / Traction | A | `#F2F2F2` |
| Closing / CTA | B | Navy gradient |

---

## 7. Animation Settings

```javascript
{
  transition: 'fade',
  transitionSpeed: 'fast',
  backgroundTransition: 'fade'
}
```

No zoom, convex, or slide transitions.

---

## 8. Word Limits

| Slide Type | Max Words |
|------------|-----------|
| Title | 15 |
| Section Break | 8 |
| KPI Grid | 6 per KPI + 8 descriptor |
| Assertion | 15 |
| Assertion + Evidence | 35 |
| Card Grid | 8 per card (stat + 1-line desc) |
| Quote | 25 |
| Dual List | 6 per item |
| Stat Strip | 4 per stat + 8 descriptor |
| Closing | 15 |

---

## 9. Content Rhythm

- After every **2-3 information slides**, insert a section break or stat highlight
- Alternate Theme A and Theme B sections for visual variety
- **30-40% of slides** should be Theme B (dark) for contrast
- KPI / stat slides create natural pauses — use them as rhythm markers
- Footer is consistent across all slides — never omit it

---

## 10. RevealJS HTML Patterns

### Title slide (Theme A)
```html
<section data-background-color="#F2F2F2">
  <div class="label" style="color:#CC0000;">CATEGORY LABEL</div>
  <div class="g-accent-bar"></div>
  <h1 style="font-weight:900; font-size:3.3rem;">Assertion headline here.</h1>
  <p class="lead" style="color:#737373;">Supporting context in one line.</p>
</section>
```

### Section break (Theme B)
```html
<section data-background="radial-gradient(ellipse at 30% 20%, #044386 0%, #0C315E 70%)">
  <div class="label" style="color:#7EB8E8;">01 — SECTION NAME</div>
  <h1 style="font-weight:900; font-size:4rem; color:#fff;">Section headline.</h1>
</section>
```

### KPI grid (Theme A)
```html
<section data-background-color="#F2F2F2">
  <div class="label" style="color:#CC0000;">METRICS LABEL</div>
  <h1 style="font-weight:900;">Headline assertion.</h1>
  <div class="grid-3">
    <div>
      <p class="stat-label" style="color:#737373;">Context</p>
      <p class="stat-hero" style="font-weight:900; color:#3E3E3E;">$372.8B</p>
      <div class="g-accent-bar"></div>
      <p style="font-size:0.9rem;">Up <strong>9.3%</strong> year over year</p>
    </div>
    <!-- repeat for each KPI -->
  </div>
</section>
```

### Card grid (Theme B)
```html
<section data-background="radial-gradient(ellipse at 30% 20%, #044386 0%, #0C315E 70%)">
  <div class="label" style="color:#7EB8E8;">CATEGORY</div>
  <h1 style="color:#fff; font-weight:900;">Headline.</h1>
  <div class="grid-3">
    <div class="card" style="background:#073261; border-radius:14px; padding:20px;">
      <p style="font-weight:700; font-size:0.9rem; color:#fff;">Card title</p>
      <p class="stat" style="font-weight:900; font-size:2.5rem; color:#fff;">4.1M</p>
      <p style="font-size:0.75rem; color:#AFCDEE;">Description</p>
    </div>
    <!-- repeat -->
  </div>
</section>
```

### Quote (Theme B)
```html
<section data-background="radial-gradient(ellipse at 30% 20%, #044386 0%, #0C315E 70%)">
  <blockquote style="border:none; font-size:2.5rem; font-weight:700; color:#fff; max-width:80%;">
    "Quote text here."
  </blockquote>
  <p style="color:#AFCDEE; margin-top:1rem;">— Attribution, Role</p>
</section>
```

### Dual list / comparison (Theme B)
```html
<section data-background="radial-gradient(ellipse at 30% 20%, #044386 0%, #0C315E 70%)">
  <h1 style="color:#fff; font-weight:900;">Headline.</h1>
  <div class="grid-2">
    <div>
      <h3 style="color:#AFCDEE;">Tailwinds</h3>
      <p style="color:#AFCDEE;">✓ Item one</p>
      <p style="color:#AFCDEE;">✓ Item two</p>
    </div>
    <div>
      <h3 style="color:#E8A598;">Headwinds</h3>
      <p style="color:#E8A598;">x Item one</p>
      <p style="color:#E8A598;">x Item two</p>
    </div>
  </div>
</section>
```

---

## Size Comparison: Generic vs Bold vs Corporate

| Property | Generic | Bold | Corporate |
|----------|---------|------|-----------|
| Font | Nunito Sans | Space Grotesk + Inter | Space Grotesk + Inter |
| H1 | 40pt / 3.3rem | max 9rem | max 7rem |
| KPI | 64pt / 5.3rem | max 14rem | max 12rem |
| Body | 16pt / 1.3rem | max 2rem | max 2rem |
| Accent | Red #CC0000 | Blue #0066cc | Blue #3b82f6 |
| Background | #F2F2F2 / navy | White / dark | White / dark |
| Character | Corporate-polished | Dramatic | Professional |
| Dual theme | Yes (A/B) | No | No |
| Emoji | Never | Allowed | Allowed |

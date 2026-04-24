# Stage: Design

Apply slide design principles — structure each slide for maximum comprehension, minimum cognitive load.

## Inputs

- `story.md` — the narrative arc with beats and slide titles
- `data.md` — chart specs and data narrative (if applicable)
- `deck.yaml` — audience, mode

## Core principle

**Audience-centered design.** Every decision serves audience understanding, not presenter convenience.

## Process

### 1. Map story beats to slide types

Read `story.md`. For each beat, assign a slide type:

| Content | Slide type |
|---------|-----------|
| Opening identity | Title slide |
| Transition between sections | Section break (dark bg) |
| Single dramatic number | Hero stat |
| Single thesis statement | Assertion (impact text) |
| Claim with supporting visual | Assertion + Evidence (the workhorse) |
| 2-4 parallel items | Card grid |
| Sequential progression | Timeline / Phases |
| Before vs. after | Comparison (A vs B) |
| Expert quote or testimonial | Quote slide |
| Processing pause | Breath slide |
| Final ask | Closing / CTA (dark bg) |
| Key concept, one word | Single Word slide |

### 2. Apply assertion-evidence structure

Replace every bullet-point slide with:
- **Assertion:** Complete sentence as the slide title stating the point
- **Evidence:** Visual that supports the assertion (chart, diagram, image)

Instead of:
```
Key findings:
• Data shows increase
• Users engaged more
• Revenue improved
```

Use three separate slides:
- "User engagement increased 43% after redesign" + chart
- "Defect rates dropped 30% in first sprint" + data
- "Total cost reduced by $2M annually" + comparison

### 3. Design one concept per slide

Each slide must answer: "What is the ONE thing I want them to take from this?"

If you can't answer in one sentence, split the slide.

### 4. Mark essential vs. expandable

For time flexibility, tag each slide:
- **Essential:** Must cover in any version
- **Standard:** Include with normal time
- **Expandable:** Include only with extra time

### 5. Plan progressive disclosure

For complex information, specify fragment order (what appears first, second, third). Use for:
- Building up a diagram step by step
- Revealing comparison data one side at a time
- Walking through a process sequentially

### 6. Coordinate spoken vs. shown

| Show on slide | Speak aloud |
|---------------|-------------|
| Key assertion (headline) | Elaboration and context |
| Visual evidence (chart/image) | Interpretation ("notice how...") |
| Critical data points | Methodology and caveats |
| Next step / CTA | Why it matters |

### 7. Write the slide spec

For each slide, write:

```markdown
## Slide N: [Title — the assertion sentence]

**Type:** [from slide type table]
**Priority:** essential | standard | expandable
**Visual:** [what the audience sees — chart type, layout, key visual]
**Speaker notes:** [1-2 sentence summary of what to say]
**State change:** [if applicable — question, demo, interaction]
**Transition:** [how this connects to next slide]
```

Save these as individual files in `slides/` directory.

## Output structure

```
slides/
├── 01-title.md
├── 02-section-problem.md
├── 03-beat1-what-is.md
├── 04-beat1-what-could-be.md
├── ...
├── NN-closing-cta.md
└── outline.md          (summary table of all slides)
```

`outline.md` contains:
```markdown
| # | Title | Type | Priority | Est. time |
|---|-------|------|----------|-----------|
| 1 | [title] | Title | essential | 30s |
| 2 | [section] | Section Break | essential | 10s |
| ... | ... | ... | ... | ... |
| Total | | | | Xm |
```

## Slide count guidance

- 1 slide per minute of speaking (rough max)
- 20-minute talk → 15-25 slides
- More slides with less content > fewer dense slides
- Section breaks and breath slides count toward total

## Visual principles

- **3-5 colors max** from a consistent palette
- **2-3 fonts** with clear hierarchy (display, body, mono)
- **Whitespace** — let content breathe
- **Consistency** — same layouts for same content types
- **Contrast** — vary section break colors for visual rhythm

## Design system baseline: Generic templates

The default theme (`themes/generic.md`) provides 10 reference templates in `design-system-assets/templates/`. Use these as the baseline layout vocabulary when assigning slide types.

### Template palette

| # | Template | Theme | Maps to slide type |
|---|----------|-------|--------------------|
| 01 | Title (light) | A | Title slide |
| 02 | Title (dark) | B | Title slide (strategic/pitch) |
| 03 | Section divider | B | Section break |
| 04 | KPI grid | A | Hero stat / Stat cluster |
| 05 | Table + narrative | A | Assertion + Evidence |
| 06 | Card grid | B | Card grid |
| 07 | Quote | B | Quote slide |
| 08 | Outlook / dual list | B | Comparison / Tailwinds-Headwinds |
| 09 | Sidebar navigation | B | Timeline / multi-topic summary |
| 10 | Stat strip | A | Stat cluster (horizontal) |

### Choosing sub-theme per slide

- **Theme A (light, #F2F2F2):** Data-heavy slides, KPI grids, tables, stat strips
- **Theme B (dark navy):** Section breaks, card grids, quotes, vision/CTA slides
- Alternate A and B sections for visual rhythm
- Title slide: use A for operational/earnings decks, B for strategic/pitch decks

### Content rules from the design system

- No emoji — use Unicode glyphs: ▶ ✓ × ▲ ▼ → ●
- No italics — bold (700) only for emphasis
- Two-tier headings: uppercase label (accent color) above H1 (900 weight)
- Accent bar (40-56px wide, 3-4px tall) between label and content
- Footer on every slide: page number + legal + logo reference
- KPI numbers at 64pt+ (900 weight) as visual centerpiece

## Edit mode

When `slides/` already exists:
- Ask: "Which slide needs work? Or is it the overall flow?"
- Can edit a single slide spec without touching others
- Can reorder by renumbering files
- Can change a slide's type (e.g., convert bullet slide to card grid)

## Output contract

- Create `slides/` directory with individual slide specs + `outline.md`
- Update `deck.yaml`: set `stages.design.done: true`, `stages.design.file: slides/`, `stages.design.updated: <today>`

## Anti-patterns (from presentation-design diagnostic)

| Anti-pattern | Symptom | Fix |
|---|---|---|
| **Data Dump** | Every slide packed with uninterpreted data | One insight per slide, state conclusion first |
| **Script Reader** | Slides contain speaker's full script | Slides show; speaker tells. Separate the channels. |
| **Template Trap** | Generic template applied blindly | Design serves message, not the other way |
| **Animation Circus** | Effects on everything | Animation only for progressive disclosure |
| **Bullet Point Disease** | Every slide is a bullet list | Assertion-evidence structure instead |

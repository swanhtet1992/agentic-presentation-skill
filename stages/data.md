# Stage: Data

Shape the data narrative — turn numbers into a story arc that supports the presentation.

## Inputs

- `story.md` — which beats need data support
- `deck.yaml` — audience (determines detail level)
- User's raw data: metrics, charts, benchmarks, research

## When to use this stage

Not every deck needs a data stage. Skip if:
- The deck is purely vision/narrative (no numbers to present)
- Data is minimal (one or two stats woven into story beats)

Use this stage when:
- Multiple data points need to be sequenced into a coherent argument
- You're presenting analytics, QBRs, or research findings
- The audience expects evidence-backed recommendations

## Three Pillars

| Pillar | Purpose | What you produce |
|--------|---------|-----------------|
| **Data** | Evidence | Numbers, trends, comparisons |
| **Narrative** | Meaning | Context, causation, implications |
| **Visuals** | Clarity | Chart type, annotation, highlight strategy |

Every data point must have all three. A number without context is noise. A chart without a headline is decoration.

## Process

### 1. Audit the data needs

Read `story.md`. For each beat, identify:
- What claim is being made?
- What data would prove it?
- Does the user have this data, or do we need to ask?

List gaps: "Beat 2 claims churn decreased — do you have the actual numbers?"

### 2. Shape the narrative arc

Sequence data points using: **Hook → Context → Rising Action → Climax → Resolution → Call to Action**

```markdown
## Data Narrative: [Deck Title]

### Hook
[Surprising headline stat that grabs attention]
"We're losing $2.4M annually to preventable churn."

### Context
[Baseline — where things stand today, industry benchmarks]

### Rising Action
[Build through 2-3 data points that escalate the tension]
- Data point 1 → what it means
- Data point 2 → what it means (builds on #1)
- Data point 3 → the pattern becomes clear

### Climax (The Key Insight)
[The data point that makes everything click]
"Customers who don't engage in the first 14 days are 4x more likely to churn."

### Resolution
[What the data tells us to do]
"Implement 14-day onboarding sequence."

### Call to Action
[Specific ask backed by the numbers]
"Approve $50K budget. Expected ROI: 8x in 12 months."
```

### 3. Specify chart types

For each data point, recommend:

| Data type | Recommended chart | When to use |
|-----------|------------------|-------------|
| Trend over time | Line chart | Adoption, growth, performance |
| Dramatic gap | Horizontal bars (contrast length) | Before/after, gap analysis |
| Comparison | Side-by-side bars or table | Competitors, options, segments |
| Composition | Donut or stacked bar | Market share, allocation |
| Cumulative change | Waterfall | Revenue bridge, variance |
| Positioning | 2x2 matrix | Strategy, competitive landscape |
| Milestones | Timeline with nodes | Roadmap, history |

### 4. Write insight-led headlines

Every chart must have a headline that states the conclusion, not the topic:

- BAD: "Q4 Sales Analysis"
- GOOD: "Q4 Sales Beat Target by 23% — Content Marketing Drove the Spike"

- BAD: "Customer Churn Report"
- GOOD: "We're Losing $2.4M to Preventable Churn"

Formula: **[Specific Number] + [Business Impact] + [Actionable Context]**

### 5. Annotate, don't decorate

For each chart, specify:
- **What to highlight:** The key data point (circle it, bold it, color it)
- **What to annotate:** Contextual labels ("Product Launch +32% spike")
- **What baseline to show:** Industry average, previous period, target line
- **What to remove:** Gridlines, legends, and axes that don't add information

## Chart design standards (McKinsey-grade)

When the audience is executive/board-level, apply:

- **Background:** White, no gradients
- **Text:** Black primary, dark grey secondary
- **Accent:** Deep blue (#1E3A8A) for primary data, grey for comparison
- **Typography:** Serif headlines (Georgia/Times), sans-serif labels (Inter/Helvetica)
- **Layout:** Landscape 16:9, always
- **Density:** Information-heavy but uncluttered — every element earns its place
- **No decoration:** No 3D effects, no shadows on bars, no gradient fills

## Edit mode

When `data.md` already exists:
- Ask: "What's not landing? A specific chart? The overall sequence?"
- Common fixes:
  - "Data dump" → ruthlessly cut to 3-5 key data points
  - "No story" → resequence using the narrative arc
  - "Charts are confusing" → simplify chart type, add headline
  - "Missing context" → add baselines, industry benchmarks

## Output contract

Write `data.md` to working directory with:
- The data narrative arc (hook through CTA)
- Chart specifications for each data point (type, headline, annotations)
- Any data gaps flagged for the user

Update `deck.yaml`: set `stages.data.done: true`, `stages.data.file: data.md`, `stages.data.updated: <today>`

## Anti-patterns

- **Data dump:** 10 charts on one slide, no hierarchy. Cut to what matters.
- **Fabricated data:** Never invent numbers. If user hasn't provided metrics, ask.
- **Chart without headline:** Every chart needs an insight-led title sentence.
- **Methodology first:** Don't lead with "we surveyed 500 people." Lead with the insight, then source.
- **Round-number fantasy:** "$1T TAM" without credible math. Bottom-up > top-down.

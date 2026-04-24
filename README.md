# Present — Unified Presentation Skill

A composable Claude Code skill for product and strategy teams. Covers the full pipeline from problem framing through rendered slides — enter at any stage, resume across sessions.

## How it works

```
SKILL.md (router — always loaded, ~120 lines)
    ↓ detects intent + reads deck.yaml
    ↓ loads exactly ONE stage file

    ┌─────────┐   ┌─────────┐   ┌─────────┐   ┌──────────┐   ┌──────────┐
    │  FRAME  │ → │  STORY  │ → │  DATA   │ → │  DESIGN  │ → │  RENDER  │
    └─────────┘   └─────────┘   └─────────┘   └──────────┘   └──────────┘
    Raskin +       Duarte +       Hook→CTA      Assertion-     RevealJS
    MITRE          Minto BLUF     arc + McKinsey evidence +     HTML
    discovery      + Wes Kao      chart catalog  anti-patterns  (3 themes)
```

**Enter anywhere.** Say "tighten the narrative" → loads `stages/story.md` only.
**Resume anytime.** `deck.yaml` tracks which stages are done, locked, and where artifacts live.
**No bloat.** Only the active stage is loaded into context. Never all 5 at once.

## Directory structure

```
├── SKILL.md                 ← The router (this is the skill)
├── stages/
│   ├── frame.md             ← Problem framing + strategic positioning
│   ├── story.md             ← Narrative arc construction
│   ├── data.md              ← Data storytelling + chart specs
│   ├── design.md            ← Slide-by-slide design specs
│   └── render.md            ← HTML generation (RevealJS)
├── modes/
│   ├── full-deck.md         ← Default: product/strategy deck
│   ├── exec-brief.md        ← 1-page BLUF (Minto Pyramid)
│   ├── pitch-deck.md        ← 10-slide async-readable investor deck
│   └── fundraising.md       ← Reid Hoffman / Sequoia 3-act
├── themes/
│   ├── generic.md           ← Default: dual-tone corporate design system (A/B)
│   ├── bold.md              ← Dramatic, minimal
│   ├── corporate.md         ← Information-dense, executive
│   └── delft.md             ← Warm, editorial
├── design-system-assets/
│   ├── colors_and_type.css  ← Design system tokens (colors, type scale, spacing)
│   ├── assets/              ← SVG logos and decorative elements
│   └── templates/           ← 10 reference HTML templates (baseline layouts)
├── scripts/
│   └── deck.py              ← CLI: init, status, lock, unlock, complete
├── sources/                 ← 17 upstream repos (raw, .git stripped)
└── archive/                 ← 23 original skills (reference only, never loaded)
```

## Frameworks distilled into each stage

| Stage | Primary framework | Merged from |
|-------|------------------|-------------|
| **frame** | Andy Raskin Strategic Narrative + MITRE Problem Framing Canvas | strategic-narrative, problem-framing-canvas, first-principles |
| **story** | Nancy Duarte What Is/Could Be + Minto Pyramid BLUF | giving-presentations, pyramid-principle, communication-storytelling |
| **data** | Hook→Climax→CTA arc + McKinsey chart catalog | data-storytelling, mckinsey-style-visualization, visual-storytelling-design |
| **design** | Assertion-evidence + anti-pattern diagnostic | presentation-design |
| **render** | RevealJS 4.6.1 + Generic design system + speaker notes | revealjs-presenter |

## Modes (overlay parameters, not separate pipelines)

| Mode | Use case | Key override |
|------|----------|-------------|
| `full-deck` | Product/strategy presentation (default) | Duarte arc, 15-30 slides |
| `exec-brief` | Leadership one-pager | Minto BLUF, single page, no slides |
| `pitch-deck` | Investor deck (async-readable) | 10-slide arc, forwardable test |
| `fundraising` | Capital raise narrative | 3-act structure, Reid Hoffman formula |

## Quick start

1. Install as a Claude Code skill (copy `SKILL.md` to your `.claude/skills/`)
2. Say: "Make a deck about [topic]" → router initializes `deck.yaml` and starts framing
3. Work through stages at your own pace — or jump to any stage directly
4. Say: "deck status" to see where you are

## Attribution

Built from 23 proven open-source Claude Code skills. Original sources preserved in `archive/` and `sources/`. See the archive README for full upstream credits and licenses.

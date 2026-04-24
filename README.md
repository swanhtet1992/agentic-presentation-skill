# Present

A composable Claude Code skill that helps you think, write, and design presentations. Not a template filler — a thinking partner that walks you from "I have a vague idea" to polished RevealJS slides with a real narrative arc.

Built for product and strategy teams. Works for investor pitches, board decks, team updates, conference talks, and one-page executive briefs.

## Install

Symlink or copy the entire directory into your Claude Code skills folder:

```bash
# Symlink (recommended — edits stay in sync)
ln -s /path/to/presentation-skill ~/.claude/skills/present

# Or copy
cp -r /path/to/presentation-skill ~/.claude/skills/present
```

That's it. No dependencies, no build step. The skill activates automatically when you talk about presentations.

## Use it

Start a Claude Code session in any project directory and say what you need. The skill picks up on intent — you don't need to memorize commands.

### Start a new deck

```
"Make a deck about our Q2 product strategy for leadership"
"I need a pitch deck for my startup"
"Help me put together a fundraising narrative"
"Create an exec brief on the infrastructure migration"
```

The skill asks you three things — topic, audience, mode — then starts helping you think through the problem.

### Jump into any stage

You don't have to start from scratch. Enter wherever you are in your process:

```
"Brainstorm the framing for this presentation"     → frame
"Help me craft the story arc"                       → story
"Shape the data narrative for these metrics"        → data
"Design the slide layouts"                          → design
"Render the slides"                                 → render
```

### Refine what you have

Already have a draft? The skill detects existing work and switches to edit mode:

```
"Tighten the narrative"
"The framing feels off — the stakes aren't clear enough"
"Redesign slide 7"
"Re-render with the bold theme"
"The opening hook is weak"
```

### Check progress

```
"Deck status"
"Where are we?"
```

### Lock stages you're happy with

```
"Lock the framing"            → won't be overwritten
"Unlock the story"            → open it back up for editing
```

## The pipeline

Five stages, each independent. Run all five in order or cherry-pick what you need.

```
frame → story → data → design → render
```

**Frame** — Figure out what you're actually saying. Uses Andy Raskin's Strategic Narrative (name the shift, show the stakes, tease the promised land) or the MITRE Problem Framing Canvas when you're not sure what the real problem is.

**Story** — Build the narrative arc. Nancy Duarte's "What Is vs. What Could Be" alternating contrast, with Wes Kao's state changes every 3-5 slides to keep the room awake. Defines "the arrow" — the one sentence the audience must remember.

**Data** — Turn numbers into a story. Hook → Context → Rising Action → Climax → Resolution → CTA. McKinsey chart catalog for picking the right visualization. Every chart gets an insight-led headline, not a label.

**Design** — Map story beats to slide types. Assertion-evidence structure replaces bullet points. Each slide gets a type (hero stat, card grid, quote, comparison, etc.), a priority tag (essential/standard/expandable), and speaker notes.

**Render** — Generate a self-contained RevealJS HTML file. One file, zero external dependencies beyond CDN fonts. Opens in any browser. Speaker notes accessible with the `S` key.

Each stage produces a file (`frame.md`, `story.md`, `data.md`, `slides/`, `dist/presentation.html`). State is tracked in `deck.yaml` so you can close the session and come back tomorrow.

## Modes

Modes change how the stages behave — they're parameter overlays, not separate pipelines.

| Mode | What it produces | Key difference |
|------|-----------------|----------------|
| `full-deck` | 15-30 slide product/strategy deck | Duarte arc, full narrative |
| `exec-brief` | 1-page BLUF summary | Minto Pyramid, no slides, 2-minute read |
| `pitch-deck` | 10-slide investor deck | Must pass the "forwardable test" — each slide works standalone |
| `fundraising` | Raise narrative + deck | Reid Hoffman thesis formula, 3-act structure |

The skill auto-detects mode from context ("pitch deck" → `pitch-deck`, "brief for leadership" → `exec-brief`) or asks if it's ambiguous.

## Themes

Four visual themes control colors, typography, spacing, and content density.

| Theme | Font | Character | Best for |
|-------|------|-----------|----------|
| `generic` | Nunito Sans | Dual-tone corporate (light A + dark navy B) | Default — most decks |
| `bold` | Space Grotesk + Inter | Dramatic, minimal, high-contrast | Conference talks, big screens |
| `corporate` | Space Grotesk + Inter | Information-dense, professional | Board meetings, detailed reports |
| `delft` | DM Serif Display + DM Sans | Warm, editorial, refined | Academic, design, culture topics |

The **Generic** theme has two sub-themes that can be mixed per-slide:
- **Theme A** (light) — `#F2F2F2` background, red `#CC0000` accent. Good for data, KPIs, tables.
- **Theme B** (dark navy) — `#0C315E` gradient background, blue accents. Good for section breaks, cards, quotes, CTAs.

## Design system

The Generic theme includes a complete design system with 10 reference HTML templates:

| # | Template | Layout |
|---|----------|--------|
| 01 | Title (light) | Label + accent bar + large headline + subtitle |
| 02 | Title (dark) | Navy gradient + headline + decorative elements |
| 03 | Section divider | Number + category + headline + speaker name |
| 04 | KPI grid | 3-up hero statistics with accent bars |
| 05 | Table + narrative | Two-column: data table + highlights panel |
| 06 | Card grid | 2x3 metric cards on dark background |
| 07 | Quote | Large quote with attribution |
| 08 | Outlook / dual list | Tailwinds vs. headwinds with check/cross markers |
| 09 | Sidebar + content | Tab navigation + detail panel |
| 10 | Stat strip | Horizontal row of 3 statistics |

These templates live in `design-system-assets/templates/` and serve as the baseline visual vocabulary. The skill uses them as reference patterns — not rigid constraints.

Content rules baked into the Generic theme:
- No emoji — Unicode glyphs only (▶ ✓ x ▲ ▼ →)
- No italics — bold for emphasis
- Two-tier headings: small uppercase label above large headline
- Accent bars (40-56px wide, 3-4px tall) as visual separators
- KPI numbers at 64pt as slide centerpieces
- Footer on every slide with page number

## Creative usage

Some ways to use this beyond "make me a deck":

**Just brainstorm.** Run only the frame stage to clarify your thinking. "I have a vague idea about repositioning our product — help me frame it." You get a structured brief without committing to slides.

**Story-first, then diverge.** Run frame + story to build a narrative arc, then take the `story.md` output and write your slides manually in Keynote or Google Slides. The story stage works as a standalone thinking tool.

**Data storytelling only.** Jump straight to the data stage with your metrics. "I have these quarterly numbers — help me build a data narrative." You get chart specs, insight-led headlines, and a narrative arc for your data.

**Redesign existing slides.** Skip frame and story entirely. "Here's my current deck outline — redesign the slide layouts using assertion-evidence structure." The design stage diagnoses anti-patterns (bullet point disease, data dumps, template trap) and restructures.

**Quick render.** Already have slide specs? "Render these slide descriptions as RevealJS." The render stage generates HTML from whatever you give it.

**Mix modes mid-stream.** Start with `full-deck` mode for the framing, then switch to `exec-brief` for the final output. The mode only affects the active stage.

**Theme experiments.** "Re-render this with the delft theme" or "Switch to bold for a conference version." Same content, different visual treatment.

**Resume across sessions.** Close Claude Code, come back next week, say "continue the deck" — the skill reads `deck.yaml` and picks up where you left off.

## Directory structure

```
present/
  SKILL.md                   <- The skill entry point (router)
  stages/
    frame.md                 <- Problem framing + strategic positioning
    story.md                 <- Narrative arc construction
    data.md                  <- Data storytelling + chart specs
    design.md                <- Slide-by-slide design specs
    render.md                <- HTML generation (RevealJS)
  modes/
    full-deck.md             <- Default: product/strategy deck
    exec-brief.md            <- 1-page BLUF (Minto Pyramid)
    pitch-deck.md            <- 10-slide async-readable investor deck
    fundraising.md           <- Reid Hoffman / Sequoia 3-act
  themes/
    generic.md               <- Default: dual-tone design system (A/B)
    bold.md                  <- Dramatic, minimal
    corporate.md             <- Information-dense, executive
    delft.md                 <- Warm, editorial
  design-system-assets/
    colors_and_type.css      <- Design tokens (colors, type scale, spacing)
    assets/                  <- SVG logos and decorative elements
    templates/               <- 10 reference HTML templates
  scripts/
    deck.py                  <- CLI helper: init, status, lock, unlock, complete
```

Only `SKILL.md` loads at activation. Stage files load one at a time on demand. The full skill is ~130 lines in context at any moment, not 800+.

## Frameworks

| Stage | What it uses | Origin |
|-------|-------------|--------|
| Frame | Andy Raskin Strategic Narrative, MITRE Problem Framing Canvas | strategic-narrative, problem-framing-canvas, first-principles |
| Story | Nancy Duarte What Is/Could Be, Minto Pyramid (BLUF), Wes Kao state changes, Tristan de Montebello bow-and-arrow | giving-presentations, pyramid-principle, communication-storytelling |
| Data | Hook-Climax-CTA arc, McKinsey chart catalog, insight-led headlines | data-storytelling, mckinsey-style-visualization |
| Design | Assertion-evidence structure, anti-pattern diagnostic | presentation-design |
| Render | RevealJS 4.6.1, dual-tone design system, speaker notes | revealjs-presenter |

## Attribution

Consolidated from 23 open-source Claude Code skills. Original sources preserved in `sources/` (17 upstream repos, `.git` stripped) and `archive/` (23 original skill directories). These directories are gitignored — they're reference material, not part of the active skill.

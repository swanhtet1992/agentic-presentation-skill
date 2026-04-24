# Stage: Render

Generate the final presentation artifact from slide specs.

## Inputs

- `slides/` — individual slide specifications from design stage
- `slides/outline.md` — slide order and types
- `deck.yaml` — mode (determines output format)

## Default output: RevealJS HTML

Generate a single, self-contained HTML file using RevealJS 4.6.1 via CDN.

### Technical foundation

```javascript
Reveal.initialize({
  hash: true,
  center: true,
  transition: 'fade',
  transitionSpeed: 'fast',
  backgroundTransition: 'fade',
  width: 1920,
  height: 1080,
  margin: 0.08,
  minScale: 0.2,
  maxScale: 2.0
});
```

### Fonts (via Google Fonts)

Font depends on theme:

- **Generic (default):** Nunito Sans 400/700/900
- **Bold:** Space Grotesk (display) + Inter (body) + JetBrains Mono (stats)
- **Corporate:** Space Grotesk (display) + Inter (body) + JetBrains Mono (stats)
- **Delft:** DM Serif Display (display) + DM Sans (body) + JetBrains Mono (mono)

### Theme selection

Read the theme file from `themes/` directory relative to this skill. Available themes:

| Theme | File | When to use |
|-------|------|-------------|
| Generic | `themes/generic.md` | **Default** — dual-tone corporate design system (Theme A light + Theme B navy) |
| Bold | `themes/bold.md` | Dramatic, minimal, high-impact conference talks |
| Corporate | `themes/corporate.md` | Information-dense, executive-friendly |
| Delft | `themes/delft.md` | Warm, editorial, distinctive |

**Use Generic unless the user requests otherwise.** The Generic theme provides two sub-themes (A/B) that can be mixed per slide for visual rhythm.

Mode-to-theme defaults:
- `full-deck` → Generic (Theme A primary)
- `exec-brief` → Generic (Theme A only) or Corporate
- `pitch-deck` → Generic (Theme B primary)
- `fundraising` → Generic (Theme B primary)

The theme file contains complete CSS variables, typography rules, word limits, and content rhythm rules. **Read the entire theme file before generating any slides.**

### Design system assets

When using the Generic theme, reference the design system:
- **CSS tokens:** `design-system-assets/colors_and_type.css`
- **Template reference:** `design-system-assets/templates/` (10 HTML templates showing baseline layouts)
- **SVG assets:** `design-system-assets/assets/` (logo and decorative elements — replace with user's brand assets)

Inline the CSS variables from `colors_and_type.css` into the generated HTML. Do not link to external CSS files — the output must be self-contained.

### Slide type → HTML mapping

For each slide in `slides/outline.md`, convert the spec to the appropriate HTML structure:

- **Title** → `<section class="centered">` with label + h1 + bar + lead
- **Section Break** → `<section class="centered" data-background-color="var(--bg-dark)">`
- **Hero Stat** → `<p class="stat-hero text-accent-1">` centered
- **Assertion + Evidence** → h2 headline + bar + grid layout with visual
- **Card Grid** → `<div class="grid-2">` or `grid-3` with card components
- **Timeline** → `<div class="grid-4">` with numbered phases
- **Comparison** → Two cards side by side with contrasting accent colors
- **Quote** → `<blockquote>` centered with attribution
- **Breath** → Minimal centered content on secondary background
- **Closing/CTA** → Centered on dark background with contact/next step

### Speaker notes

Every slide gets `<aside class="notes">` with:
- Transition from previous slide
- Main talking points (NOT a script — prompts and context)
- Bridge to next slide

Access via pressing `S` during presentation.

### Progressive disclosure

Use RevealJS fragments for staged reveals:
```html
<div class="fragment">Content appears on click/advance</div>
```

### Data visualizations

For charts specified in `data.md`:
- Simple comparisons → inline SVG bars
- Process flows → HTML/CSS with flexbox
- Complex data → recommend Chart.js or external tool
- Never fabricate data points

### Pre-flight checklist

Before delivering the HTML file:

- [ ] Main message clear within first 2 slides
- [ ] One concept per slide throughout
- [ ] Section breaks between major topics
- [ ] Closing has clear call to action
- [ ] No slide exceeds theme word limits
- [ ] Assertion-evidence used (not bullet lists)
- [ ] Stats have context labels
- [ ] Consistent color accents
- [ ] Typography hierarchy clear
- [ ] All fonts load from CDN
- [ ] RevealJS initializes without errors
- [ ] Speaker notes on every slide
- [ ] Color contrast meets WCAG AA (4.5:1)

## Output

- Write `dist/presentation.html` (self-contained, zero external deps except CDN)
- Open in browser for the user to preview
- Update `deck.yaml`: set `stages.render.done: true`, `stages.render.file: dist/presentation.html`, `stages.render.updated: <today>`

## Re-render

When the user says "re-render" or "rebuild slides":
- Re-read `slides/` for any changes
- Regenerate `dist/presentation.html`
- Don't touch upstream artifacts (story, data, design)

## Edit mode

When the user wants to fix a specific slide:
- "Fix slide 7" → read `slides/07-*.md`, update the HTML for that section only
- "Change the theme" → re-read new theme file, regenerate all CSS variables
- "Add speaker notes to slide 3" → add `<aside class="notes">` to that section

## Alternative outputs

For modes that need different formats:
- **exec-brief:** Single-page HTML or PDF (not slides — see `modes/exec-brief.md`)
- **pitch-deck:** Same RevealJS but with 10-slide constraint, or export to PDF via print stylesheet

## Anti-patterns

- **Fighting the framework:** Don't add flexbox centering when `center: true` is set
- **Viewport escalation:** Always use `clamp()` for font sizes — `clamp(4rem, 10vw, 8rem)`
- **Background on sections:** Never set `background` on `.reveal .slides section` — use `data-background-color` instead
- **Generic aesthetic:** No purple gradients, no Inter-on-white-with-nothing-else. Use theme accents with intention.
- **Ignoring the design system:** When using the Generic theme, follow its content rules — no emoji, no italics, two-tier headings, accent bars, footer on every slide. These are the baseline, not optional.

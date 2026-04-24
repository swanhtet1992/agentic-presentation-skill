# Mode: Pitch Deck

10-slide async-readable investor deck. Must work without a presenter in the room.

## Parameters

| Parameter | Value |
|-----------|-------|
| Slide count | 10 (hard max 15 + appendix) |
| Frame approach | Strategic Narrative — focus on "the shift" |
| Story approach | 10-slide startup arc (below) |
| Data depth | Traction-first — charts over text |
| Design theme | Bold |
| Output | RevealJS HTML or PDF |
| Time target | 30-60 seconds per slide (async reading) |

## The 10-slide arc

| # | Slide | Content |
|---|-------|---------|
| 1 | **Title** | Company name, one-liner, optional traction hook |
| 2 | **Problem** | Customer pain with evidence — who, why urgent |
| 3 | **Solution** | Before → After transformation, not feature list |
| 4 | **Traction** | Charts: revenue, users, growth, logos |
| 5 | **Market** | TAM/SAM/SOM with bottom-up math |
| 6 | **Business Model** | How you make money, unit economics |
| 7 | **Competition** | Landscape matrix, your differentiation |
| 8 | **Team** | Photos, credentials, why this team wins |
| 9 | **Financials & Roadmap** | Projections, milestones, path to next round |
| 10 | **The Ask** | Amount, use of funds, CTA |

Move Traction (slide 4) earlier if numbers are strong.

## Stage overrides

### Frame
Focus the Raskin framework on investor psychology:
- The shift = market opportunity
- The stakes = why the old way can't win
- Promised land = the category you're creating
- Proof = traction, not just vision

### Story
Replace Duarte arc with the 10-slide structure above. Each slide is one idea.

### Design
- **Headlines must be standalone** — if an associate forwards this to a partner with no context, each slide must make sense alone.
- **Charts over text** for traction, market, financials
- **Bold the key phrase** in every bullet, explain after
- **High contrast** — readable at 50% zoom (how VCs review)

### Render
- PDF-ready: include print stylesheet
- File naming: `Company - Stage Deck - Month Year`
- Under 10MB

## The "Forwardable" test

Before finishing, review each slide: if someone screenshots this one slide and texts it to a partner, does it tell a complete story? If not, the headline needs more context.

## AI screening optimization

Modern VCs use AI to screen decks:
- Clear slide titles matching expected categories
- Metrics in text (not just embedded in images)
- Consistent formatting for data extraction

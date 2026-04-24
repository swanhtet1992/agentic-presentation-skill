# Stage: Story

Shape the narrative arc that will carry the deck from opening to close.

## Inputs

- `frame.md` — the strategic frame (shift, stakes, promised land, proof)
- `deck.yaml` — audience, mode
- User context about the specific content to cover

## Core framework: Duarte's "What Is vs. What Could Be"

Structure the narrative as an alternating contrast:

```
What Is (current reality)
    ↕
What Could Be (future with your idea)
    ↕
What Is (another pain point)
    ↕
What Could Be (another aspect of the vision)
    ↕
...
    →
New Bliss (the world with your idea fully adopted)
```

Each swing between "what is" and "what could be" creates tension that pulls the audience forward. End on "new bliss" — the promised land from the frame, now made vivid and concrete.

## Process (ask one at a time)

### 1. Define the arrow

Before any structure: "What is the ONE thing you want the audience to remember after this presentation?"

This is Tristan de Montebello's bow-and-arrow: the single sentence that is your arrow. Everything else — data, stories, slides — is the bow that creates tension to launch it. Write it down. If the user can't pick one, help them: "If the audience forgets everything else, what must stick?"

### 2. Map the contrast beats

Ask: "What are the 2-3 biggest gaps between current reality and the future you're proposing?"

For each gap, capture:
- **What Is:** The pain, the status quo, the cost of inaction (use specifics — numbers, quotes, scenarios)
- **What Could Be:** The improved state, the opportunity, what becomes possible

### 3. Build the arc

Arrange the contrast beats into a narrative flow:

```markdown
## Story Arc: [Deck Title]

### Opening — Hook
[Surprising fact, provocative question, or story that makes the audience lean in]
[Connects to "the shift" from frame.md]

### Beat 1 — [Name]
**What Is:** [Current pain — specific, felt, real]
**What Could Be:** [Future state — concrete, achievable, desirable]

### Beat 2 — [Name]
**What Is:** [Another dimension of the problem]
**What Could Be:** [Another dimension of the solution]

### Beat 3 — [Name] (optional)
**What Is:** [Third gap]
**What Could Be:** [Third vision]

### Climax — The Proof
[Evidence that the promised land is real — customer story, data, demo]

### Close — New Bliss + Call to Action
[The world with your idea adopted. Then: what do you want the audience to DO?]

---

### The Arrow (one sentence)
[The single thing the audience must remember]
```

### 4. Add state changes

Every 3-5 slides, insert a state change (Wes Kao):
- Ask the audience to guess a number before revealing it
- Pose a question and pause
- Show a surprising comparison
- Switch from slides to a demo or story
- Change the visual style (dark slide after light ones)

Mark where state changes go in the arc: `[STATE CHANGE: ...]`

### 5. Write slide titles as takeaways

Every slide title must be a descriptive conclusion, not a label (Andy Raskin):
- BAD: "The Problem"
- GOOD: "Our customers waste 4 hours per week on manual data entry"
- BAD: "The Team"
- GOOD: "Our team has built and scaled 3 products in this space"

Review each beat and draft the headline for each slide as a complete, standalone takeaway sentence.

## Narrative structures by mode

The Duarte arc is the default. For specific modes, overlay:

- **exec-brief mode:** Use Minto Pyramid instead — BLUF first, then 3-5 MECE support points, then risks and next actions. See `modes/exec-brief.md`.
- **pitch-deck mode:** Use the 10-slide startup arc. See `modes/pitch-deck.md`.
- **fundraising mode:** Use the 3-act raise structure. See `modes/fundraising.md`.

## Edit mode

When `story.md` already exists and the user wants to refine:
- Read the existing story arc
- Ask: "What needs work? The opening hook? A specific beat? The close?"
- Common refinements:
  - "The contrast isn't sharp enough" → sharpen the What Is with more specific pain
  - "It feels flat" → check for state changes, add a surprising data point
  - "Too long" → cut a beat, combine two contrasts
  - "The ending is weak" → strengthen the call to action with a specific ask
- Show what changed

## Output contract

- Write `story.md` to working directory
- Update `deck.yaml`: set `stages.story.done: true`, `stages.story.file: story.md`, `stages.story.updated: <today>`

## Anti-patterns to flag

- **No arrow:** If the user can't state the one thing, the story isn't focused enough
- **All "What Could Be," no "What Is":** Pure aspiration without grounded pain feels like a sales pitch
- **Data dump instead of story:** Numbers without narrative context — redirect to data stage
- **Generic slide titles:** "Agenda," "Overview," "Next Steps" — rewrite as takeaway sentences
- **No state changes:** A 20-slide monologue will lose the room
- **Starting with the company/product:** The audience is the hero. Start with their world, not yours.

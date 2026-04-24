# Stage: Frame

Establish the problem and strategic positioning before any story or slide work.

## Inputs

- `deck.yaml` for title, audience, mode
- User's raw context: product, market, challenge, opportunity

## Two modes of framing

### A. Discovery mode (user is unsure of the problem)

Use when the user says "I'm not sure what the real problem is" or when framing feels vague.

Run a compressed Problem Framing Canvas (MITRE v3):

**Phase 1 — Look Inward** (ask one at a time, conversational):
1. What is the problem as you currently understand it? Describe symptoms, not solutions.
2. Why hasn't this been solved yet? (new, hard, low priority, lack of resources, systemic)
3. How might you or your team be part of the problem? What assumptions are you making?

**Phase 2 — Look Outward:**
4. Who experiences this problem? When and where? What are the consequences?
5. Who else has it? Who doesn't? What's different about them?
6. Who benefits when this problem exists? Who's been left out of the conversation?

**Phase 3 — Reframe:**
7. Based on everything above, restate the problem: "[Who] struggles to [what] because [root cause], leading to [consequence]."
8. Create a "How Might We" statement: "How might we [action] as we aim to [objective]?"

Write the refined problem statement and HMW to `frame.md`.

### B. Positioning mode (user knows the problem — default)

Use the Strategic Narrative framework (Andy Raskin):

Guide the user through five questions (ask one at a time):

1. **Name the shift.** What has changed in the world that makes the old way untenable? This is not your product — it's a macro shift your audience already feels. ("The world has moved from X to Y.")

2. **Show the stakes.** Who wins and who loses in this new world? Paint the future for winners vs. those who cling to the old game. Make inaction feel risky.

3. **Tease the promised land.** Describe the ideal state for someone who navigates the shift well — without naming your product yet. This is aspirational, concrete, and specific to your audience.

4. **Introduce magic gifts.** What capabilities does your product/team/strategy provide that make the promised land achievable? Frame as "gifts the mentor gives the hero" — not a feature list.

5. **Show proof.** What evidence do you have? Customers, metrics, case studies, early traction. The proof must demonstrate someone reaching the promised land, not just using your product.

Write the strategic narrative brief to `frame.md`:
```markdown
# Frame: [Deck Title]

## The Shift
[What changed in the world]

## The Stakes
[Winners vs. losers in the new game]

## The Promised Land
[Ideal future state — no product name yet]

## Magic Gifts
[Capabilities that make the promised land reachable]

## Proof
[Evidence someone has already arrived]

## Problem Statement (if discovery mode)
[Refined problem + HMW statement]
```

## Edit mode

When `frame.md` already exists and the user wants to refine:
- Read the existing frame
- Ask: "What feels off? The shift? The stakes? The proof?"
- Revise only the parts the user flags
- Show a diff summary of what changed

## Output contract

- Write `frame.md` to working directory
- Update `deck.yaml`: set `stages.frame.done: true`, `stages.frame.file: frame.md`, `stages.frame.updated: <today>`
- Do NOT advance to story stage — ask user if they want to continue or lock this.

## Anti-patterns to flag

- **Feature-first framing:** If the user starts with "our product does X" — redirect: "What shift in the world makes X necessary?"
- **No audience specificity:** "Everyone" is not an audience. Push for a specific persona.
- **Solution-as-problem:** "We need a better dashboard" is a solution. The problem is what the dashboard would solve.
- **No stakes:** If losing feels painless, the frame won't motivate action.

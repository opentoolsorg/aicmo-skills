---
name: positioning-sprint
description: Sharpen product positioning into category, enemy, promise, proof, audience, and message hierarchy. Use when copy is generic, a launch or landing page needs one coherent story, or agents need approved positioning before generating marketing.
license: MIT
metadata:
  author: AICMOHQ
  category: foundation
  outputs: [positioning-brief, message-map, homepage-copy-inputs]
  related: [aicmo-gtm-context, icp-message-mining, proof-case-study-builder]
---

# Positioning sprint

Turn scattered product truth into a positioning decision. The output is not a slogan. It is a brief that tells every downstream writer what to emphasize, what to prove, and what to leave out.

## When to use

Use this skill when:

- the landing page sounds like every competitor
- different channels tell different stories
- a launch, pricing page, homepage, sales asset, or content engine needs a stronger narrative
- the product serves several possible audiences and the message is diluted

Do not use it to brainstorm slogans before evidence exists. If customer language is missing, run `icp-message-mining` first or collect it during the sprint.

## Inputs

Required:

- `aicmo-gtm-context` output or equivalent product/customer evidence
- best-fit customer segment for this positioning exercise
- current homepage, pitch, or offer copy if available
- top two or three alternatives, including the status quo

Optional:

- win/loss notes, objections, sales questions, activation data, or churn reasons
- competitor claims and category conventions
- proof assets and measurable outcomes
- constraints on claims, tone, audience, or category language

## Process

1. **Choose the battlefield.** Select the narrowest customer segment with urgent pain and credible proof. Write who this positioning is for and who it is not for.
2. **Name the real enemy.** Identify the costly current behavior, workaround, or alternative. The enemy is usually a broken workflow or status quo before it is a competitor.
3. **Select the category.** Choose the category that makes the value obvious. Evaluate whether the product should join an existing category, narrow it, or create a new frame. Prefer clarity over novelty.
4. **Write the promise.** State the measurable or observable outcome the customer wants, in language they would recognize. Avoid feature inventory.
5. **Order the proof.** Choose the strongest evidence for the promise: customer outcomes, demonstrations, metrics, comparisons, technical credibility, or founder proof of work.
6. **Define sharp tradeoffs.** Write what the product deliberately does better because of what it does not try to do. Positioning without sacrifice is usually a feature list.
7. **Build the message hierarchy.** Create one primary promise, three supporting pillars, proof under each pillar, and the objections each pillar answers.
8. **Pressure-test alternatives.** Compare at least two positioning options against clarity, urgency, differentiation, proof strength, and durability. Pick one and mark the runner-up.
9. **Translate into copy inputs.** Produce homepage headline direction, subhead direction, CTA framing, proof blocks, and language to avoid.

## Output

```markdown
# Positioning brief: <product>

## Decision
- Target segment:
- Category:
- Enemy/status quo:
- Primary promise:
- Reason to believe:
- Deliberate tradeoff:

## Message hierarchy
1. Primary promise:
   - Proof:
   - Objection answered:
2. Supporting pillar:
   - Proof:
   - Objection answered:
3. Supporting pillar:
   - Proof:
   - Objection answered:

## Language map
- Use these customer words:
- Avoid these vague words:
- Claims requiring qualification:

## Positioning options considered
| Option | Strength | Weakness | Decision |
|---|---|---|---|

## Homepage copy inputs
- Headline direction:
- Subhead direction:
- CTA framing:
- First proof block:
- Comparison framing:

## Open evidence gaps
- Gap:
- How to close it:
```

## Quality check

- A narrow segment is explicitly chosen.
- The enemy is a costly behavior or alternative, not just a rival logo.
- The promise is outcome-led and credible.
- Every pillar has proof or is marked as an evidence gap.
- The brief explains what not to say.
- A writer can produce homepage, launch, sales, and content copy from this brief without inventing a new story.

## Common failure modes

- Choosing a category because it sounds big rather than because it helps buyers understand value.
- Listing differentiators that customers do not care about.
- Treating adjectives as proof.
- Trying to keep every audience equally happy.
- Writing a tagline before making the positioning decision.
- Hiding weak proof instead of creating an evidence-generation plan.

## Automation path

Use this brief as required input for copy generation, launch assets, outreach, pricing-page work, and content planning. In AICMOHQ, store the accepted version in the workspace brain and require human approval before replacing it.

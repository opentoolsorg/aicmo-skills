---
name: aicmo-gtm-context
description: Build a reusable GTM context pack from product, customer, market, proof, and channel evidence. Use before asking an agent to plan, write, launch, or automate marketing so every downstream artifact shares the same facts and constraints.
license: MIT
metadata:
  author: AICMOHQ
  category: foundation
  outputs: [gtm-context-pack, evidence-inventory, marketing-constraints]
  related: [positioning-sprint, icp-message-mining, founder-content-engine]
---

# AICMO GTM context

Create the shared context pack an agent should use before doing marketing work. The goal is not a company biography. The goal is a compact operating brief that prevents generic, contradictory, or unsupported output.

## When to use

Use this skill when:

- starting a new marketing, launch, content, SEO, outbound, or lifecycle task
- several agents or campaigns need the same source of truth
- the product has evidence scattered across README files, landing pages, calls, reviews, issues, analytics, or founder notes
- an agent is producing generic copy because it lacks customer and proof context

Do not use it as a substitute for positioning. If the category, enemy, promise, or proof hierarchy is still undecided, run `positioning-sprint` after this skill.

## Inputs

Required:

- product name and one-sentence description
- target customer or best current customer
- the painful workflow or problem the product improves
- at least three pieces of evidence: customer quotes, sales notes, reviews, support threads, usage patterns, demo objections, launch feedback, or founder observations

Useful optional inputs:

- competitors or alternatives customers already use
- proof assets, metrics, case studies, screenshots, or customer outcomes
- channels already tried and what happened
- brand voice, claims policy, legal or compliance constraints
- pricing, packaging, activation milestones, and retention signals

If evidence is missing, mark it as missing. Do not fill gaps with plausible-sounding claims.

## Process

1. **Extract the atomic facts.** Read the supplied material and list only observable facts: who uses the product, what they were doing before, what broke, what changed, what they say in their own words, and what proof exists.
2. **Separate fact from interpretation.** Create two buckets: evidence-backed facts and founder hypotheses. Every hypothesis gets a confidence label and the evidence needed to test it.
3. **Map the buying situation.** Capture trigger events, urgency, buyer, user, economic buyer if different, switching cost, objections, and the alternative most likely to win when the customer does nothing.
4. **Inventory proof.** List every proof asset by type: customer quote, measurable result, demo artifact, comparison, technical credibility, founder credibility, community validation, or usage data. Note which assets may be public.
5. **Define claims boundaries.** Write what the product may claim, what needs qualification, and what must not be claimed yet. Include compliance, platform, privacy, and customer-permission constraints.
6. **Summarize channel implications.** Translate the facts into practical guidance: where the customer already pays attention, what language they use, which proof each channel needs, and which channels are poor fits.
7. **Compress into the context pack.** Produce a short canonical pack plus a deeper evidence appendix. The canonical pack should fit into an agent prompt without losing the important distinctions.
8. **Set refresh triggers.** Name the events that should update the pack: new customer segment, pricing change, major proof asset, launch result, churn pattern, or changed competitive claim.

## Output

Produce this structure:

```markdown
# GTM context pack: <product>

## Product truth
- Product:
- One-sentence value:
- Primary job:
- Alternatives:

## Customer truth
- Best-fit customer:
- Trigger:
- Painful current workflow:
- Desired outcome:
- Buyer/user dynamics:

## Evidence-backed language
- Customer words worth reusing:
- Problems they name:
- Outcomes they value:

## Proof inventory
| Proof | Type | Strength | Public? | Best use |
|---|---|---|---|---|

## Claims boundaries
- Safe claims:
- Qualified claims:
- Claims not yet supported:

## Channel implications
- Best-fit channels:
- Proof each channel needs:
- Poor-fit channels and why:

## Open hypotheses
| Hypothesis | Confidence | Evidence needed | Next test |
|---|---|---|---|

## Agent instruction
Use this pack as the factual source of truth. Mark unknowns instead of inventing proof. Match customer language where it is accurate, and never publish externally without human approval.
```

## Quality check

- Every important claim in the pack is tied to evidence or labeled a hypothesis.
- The pack names the customer's current alternative, including "do nothing" when relevant.
- Proof assets are separated by strength and permission to use publicly.
- The claims boundary makes unsupported marketing harder, not easier.
- The pack is short enough for repeated agent use while preserving links or references to deeper evidence.
- A second agent can use the pack without asking what the product does or who it serves.

## Common failure modes

- Writing a polished narrative before extracting facts.
- Treating founder aspiration as customer truth.
- Omitting "do nothing" as the real competitor.
- Collecting proof but not noting whether it can be used publicly.
- Making the context pack so long that agents ignore it.
- Hiding uncertainty instead of turning it into a test backlog.

## Automation path

After completing the pack, store it as `GTM-CONTEXT.md` in the product repository or workspace. Use it as required context for `positioning-sprint`, `founder-content-engine`, launch planning, outreach, and paid campaign work. In AICMOHQ, attach it to the workspace brain so future runs inherit the same evidence boundaries.

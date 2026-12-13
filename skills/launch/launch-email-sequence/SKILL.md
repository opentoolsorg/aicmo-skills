---
name: launch-email-sequence
description: Design a five-email launch sequence with segmentation, one job per email, proof-led copy, timing, suppression rules, and a single conversion action. Use when launch emails feel generic or when a launch needs owned-audience conversion.
license: MIT
metadata:
  author: AICMOHQ
  category: launch
  outputs: [launch-email-sequence, email-asset-brief, followup-rules]
  related: [product-hunt-launch, community-launch, proof-case-study-builder]
---

# Launch email sequence

Create an owned-audience launch sequence that respects attention. The output is not five interchangeable announcements; each email has a distinct job in the conversion path.

## When to use

Use this skill when:

- a launch, feature release, waitlist opening, or major proof moment needs email follow-through
- the team is about to send one generic blast to everyone
- there are different audience segments with different reasons to care
- launch emails need to feel personal, useful, and proof-led

Do not use it to manufacture urgency or hide weak value behind countdown pressure.

## Inputs

Required:

- launch date or sequence window
- primary conversion action: signup, activate, book, buy, reply, join, or try a feature
- audience segments and their relationship to the product
- proof assets: demo, customer result, useful artifact, founder story, or launch lesson

Optional:

- past email engagement or customer lifecycle stage
- waitlist/source metadata
- deliverability constraints
- suppression rules for customers, active users, or people who already converted
- founder voice examples

## Process

1. **Choose one conversion action.** Every email points toward the same primary action, even though the reason-to-care changes by segment.
2. **Segment by relationship.** Separate customers, active users, waitlist members, trial users, subscribers, past churned users, partners, and cold subscribers when data allows.
3. **Write the reason-to-care.** For each segment, answer why this launch matters now in their terms, not in company-announcement terms.
4. **Assign one job per email.** A strong default sequence is: useful anticipation, launch story, proof/demo, objection or use-case, final reminder with honest close.
5. **Draft proof-led emails.** Use short founder-style copy, one idea per email, one primary link, visible proof, and a direct but low-pressure ask.
6. **Design timing and suppression.** Decide send times, who is removed after converting, who should not receive launch mail, and when replies trigger personal follow-up.
7. **Prepare reply handling.** Draft response paths for questions, objections, bugs, praise, feature requests, and high-intent buying signals.
8. **Measure learning.** Track click quality, conversion, replies, unsubscribe reasons, and segment differences rather than only opens.

## Output

```markdown
# Launch email sequence: <launch>

## Conversion design
- Primary action:
- Success definition:
- Suppression rules:

## Segment reasons-to-care
| Segment | Relationship | Reason to care | Proof needed |
|---|---|---|---|

## Sequence
### Email 1 — useful anticipation
- Job:
- Audience:
- Subject options:
- Body draft:
- CTA:

### Email 2 — launch story
- Job:
- Subject options:
- Body draft:
- CTA:

### Email 3 — proof or demo
- Job:
- Proof asset:
- Subject options:
- Body draft:
- CTA:

### Email 4 — objection or use case
- Job:
- Objection:
- Proof:
- Body draft:
- CTA:

### Email 5 — honest close
- Job:
- Final reminder copy:
- Who receives it:
- CTA:

## Reply and follow-up rules
| Reply type | Owner | Response path |
|---|---|---|

## Measurement
- Primary metric:
- Learning metric:
- Segment comparison:
```

## Quality check

- One conversion action is consistent across the sequence.
- Segments have different reasons-to-care, not just different merge tags.
- Each email has one job and one primary CTA.
- Proof appears before urgency.
- Suppression and reply handling are designed before sending.
- Measurement includes learning, not only opens.

## Common failure modes

- Sending the same announcement to customers, waitlist members, and cold subscribers.
- Using fake personalization tokens while the message shows no real relevance.
- Leading with countdown pressure before proof.
- Letting every email ask for multiple incompatible actions.
- Forgetting to suppress people who already signed up, bought, or replied.

## Automation path

Use the sequence inside a launch runbook, then connect replies and high-intent conversions to founder follow-up. In AICMOHQ, keep drafts approval-gated and use engagement evidence to improve future lifecycle sequences.

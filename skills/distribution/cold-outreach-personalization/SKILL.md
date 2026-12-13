---
name: cold-outreach-personalization
description: Create evidence-based cold outreach with segment hypotheses, trigger research, personalization depth tiers, proof-led messages, follow-up logic, and deliverability safeguards. Use when outbound needs relevance and measurable learning rather than volume spam.
license: MIT
metadata:
  author: AICMOHQ
  category: distribution
  outputs: [outreach-segment-plan, personalization-matrix, message-followup-system]
  related: [icp-message-mining, proof-case-study-builder, founder-content-engine]
---

# Cold outreach personalization

Build outbound that earns replies through relevance and evidence. The output is a controlled outreach system, not a list of manipulative templates.

## When to use

Use this skill when:

- the team needs pipeline, customer discovery, partnerships, or design-partner conversations
- outbound messages are generic or over-personalized without relevance
- sender reputation, compliance, and deliverability matter
- the team wants to learn which segment/trigger/message combinations produce qualified replies

Do not use it for deceptive personalization, scraped spam, fake familiarity, or misleading claims.

## Inputs

Required:

- target segment hypotheses and exclusion criteria
- product promise, proof assets, and claims boundary
- outreach goal: meeting, reply, feedback, trial, partnership, or waitlist
- sending infrastructure, volume constraints, and compliance context

Optional:

- trigger sources: hiring, funding, product launches, tech stack, content, reviews, community posts, job posts, or public company signals
- CRM/enrichment data quality notes
- current reply/meeting conversion rates
- existing sequences and deliverability status

## Process

1. **Define the outreach job.** Choose one primary outcome. Customer discovery, sales meetings, and partnership recruitment require different proof and CTAs.
2. **Segment tightly.** Define segments by situation, trigger, pain intensity, and ability to benefit. Exclude poor-fit industries, sizes, regions, or roles.
3. **Build trigger hypotheses.** For each segment, identify observable signals that suggest timing or pain. Distinguish strong evidence from weak proxy data.
4. **Design personalization depth tiers.** Use tier 1 segment relevance, tier 2 trigger-specific relevance, and tier 3 deep individual research only where expected value justifies effort.
5. **Write proof-led messages.** Keep emails/DMs short: observed trigger, relevant problem hypothesis, outcome or proof, low-friction ask. Do not fake familiarity.
6. **Design follow-ups.** Each follow-up adds a new proof point, use case, question, or asset rather than repeating “bumping this.”
7. **Plan deliverability and compliance.** Use proper sending domains, warm-up, rate limits, unsubscribe/opt-out handling, accurate identity, and jurisdiction-aware consent practices.
8. **Create reply handling.** Classify positive, skeptical, referral, not-now, unsubscribe, angry, and out-of-office responses with owner and next step.
9. **Measure learning.** Track deliverability, positive reply rate, qualified conversations, trigger accuracy, segment performance, and unsubscribe/complaint signals.

## Output

```markdown
# Cold outreach personalization system

## Outreach job
- Primary outcome:
- Exclusion criteria:
- Compliance constraints:

## Segment hypotheses
| Segment | Situation | Pain hypothesis | Trigger evidence | Priority |
|---|---|---|---|---|

## Personalization depth tiers
| Tier | When used | Research needed | Example personalization |
|---|---|---|---|

## Message system
### First touch
- Trigger:
- Hypothesis:
- Proof:
- Ask:
- Draft:

### Follow-up 1 — new proof/use case
- Addition:
- Draft:

### Follow-up 2 — useful asset/question
- Addition:
- Draft:

### Final close
- Respectful close:
- Draft:

## Reply handling
| Reply type | Meaning | Response owner | Next step |
|---|---|---|---|

## Measurement
- Deliverability:
- Positive replies:
- Qualified conversations:
- Trigger accuracy:
- Stop/iterate rules:
```

## Quality check

- Segments are narrow enough that a relevant hypothesis can be written honestly.
- Personalization is evidence-based and does not pretend to know private information.
- Proof appears early and is specific to the segment.
- Follow-ups add value rather than repeat pressure.
- Deliverability, identity, opt-out, and compliance constraints are explicit.
- Measurement separates replies, qualified conversations, and trigger-learning quality.

## Common failure modes

- Using compliment-first templates that reveal no actual relevance.
- Personalizing one line while the rest of the message is generic.
- Scaling volume before knowing whether the trigger hypothesis predicts pain.
- Hiding identity, using misleading subject lines, or omitting required opt-out handling.
- Treating any reply as success, including angry or confused responses.

## Automation path

Use `icp-message-mining` to source customer language and `proof-case-study-builder` to produce evidence. In AICMOHQ, agents can draft segment-specific outreach and classify replies, but sending and any follow-up remain approval-gated.

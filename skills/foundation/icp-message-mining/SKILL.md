---
name: icp-message-mining
description: Mine customer interviews, reviews, sales notes, support threads, and community posts for ICP language, pains, triggers, objections, and desired outcomes. Use before positioning, copywriting, outreach, SEO, or lifecycle work that must sound like the customer.
license: MIT
metadata:
  author: AICMOHQ
  category: foundation
  outputs: [icp-language-map, evidence-table, message-opportunities]
  related: [aicmo-gtm-context, positioning-sprint, cold-outreach-personalization]
---

# ICP message mining

Convert raw customer evidence into a language map. The purpose is to find the exact words customers use to describe triggers, pain, stakes, desired outcomes, objections, and proof.

## When to use

Use this skill when:

- copy sounds like a vendor instead of the customer
- the team has interviews, reviews, support threads, or sales notes but no usable synthesis
- positioning, outreach, SEO, lifecycle, or launch copy needs evidence-backed language
- multiple customer segments may use different language for the same product

Do not use it to fabricate personas. If there is no customer evidence, the correct output is an evidence-collection plan.

## Inputs

Required:

- at least five pieces of customer or prospect evidence when available: interview notes, reviews, demo transcripts, sales emails, support tickets, community posts, churn notes, or survey answers
- the customer segment or product use case being mined
- permission/privacy constraints for quoting or reusing language

Optional:

- competitor reviews or public community discussions
- CRM fields, win/loss notes, or call summaries
- existing positioning and copy to compare against customer language

## Process

1. **Normalize the evidence.** Create a table of source, speaker type, segment, date, context, and evidence quality. Do not treat a founder summary and a verbatim customer quote as equal evidence.
2. **Extract verbatim language.** Pull exact phrases for trigger events, current workflow, pain, cost, desired outcome, objections, evaluation criteria, and proof.
3. **Cluster without flattening.** Group similar phrases, but keep representative verbatim examples. Do not average distinct segments into one generic voice.
4. **Score frequency and intensity.** Separate what many people say from what few people say with high urgency. Both can matter, but they imply different uses.
5. **Map language to funnel jobs.** Identify which phrases belong in awareness, landing pages, comparison pages, outreach, onboarding, proof assets, or retention messaging.
6. **Identify contradictions.** Note where customer language conflicts with company language or where different segments use incompatible frames.
7. **Create message opportunities.** Turn the strongest clusters into testable message angles, each tied to evidence and a suggested use.
8. **Define collection gaps.** End with the exact interviews, reviews, or data still needed.

## Output

```markdown
# ICP language map: <segment or use case>

## Evidence base
| Source type | Count | Quality | Notes |
|---|---:|---|---|

## Verbatim clusters
| Theme | Customer words | Frequency | Intensity | Sources |
|---|---|---:|---:|---|

## Trigger events
- Trigger:
- Evidence:
- Marketing implication:

## Pain and cost language
- Pain:
- Cost or consequence:
- Evidence:

## Desired outcome language
- Outcome:
- Evidence:
- Suitable surface:

## Objections and evaluation criteria
- Objection:
- Evidence:
- Proof needed:

## Message opportunities
| Angle | Evidence | Best use | Risk |
|---|---|---|---|

## Segment differences
- Difference:
- Evidence:
- Decision needed:

## Evidence gaps
- Missing evidence:
- How to collect it:
```

## Quality check

- Verbatim quotes are preserved where permission allows.
- Frequency and intensity are not conflated.
- Source quality is visible.
- Segment differences remain visible instead of collapsing into one persona.
- Every proposed message angle is tied to evidence.
- The output includes an evidence-collection gap list.

## Common failure modes

- Summarizing so aggressively that customer language disappears.
- Using one loud customer as the voice of the market.
- Mining only positive evidence and ignoring objections.
- Treating internal paraphrases as customer verbatim.
- Producing message angles without saying where each should be used.

## Automation path

Feed the strongest clusters into `positioning-sprint`, outreach personalization, comparison pages, SEO/GEO evidence pages, lifecycle emails, and proof assets. In AICMOHQ, store approved verbatim language in the workspace brain with permission notes.

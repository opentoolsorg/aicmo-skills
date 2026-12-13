---
name: competitor-ad-teardown
description: Analyze competitor ads and messaging into evidence-backed angle, promise, proof, offer, objection, and creative-pattern insights without copying. Use when positioning, pricing, landing pages, or campaigns need market context.
license: MIT
metadata:
  author: AICMOHQ
  category: conversion
  outputs: [competitor-ad-teardown, message-pattern-map, differentiation-opportunities]
  related: [positioning-sprint, pricing-page-improvement, proof-case-study-builder]
---

# Competitor ad teardown

Turn competitor advertising into decision inputs. The goal is not imitation; it is to understand what buyers are being trained to expect, which claims are repeated, and where credible differentiation remains.

## When to use

Use this skill when:

- competitors are actively advertising or dominating category language
- the team needs evidence for positioning, pricing, landing pages, creative, or objection handling
- competitor claims need structured comparison rather than ad hoc screenshots
- the team wants to spot saturated angles and differentiation gaps

Do not use it to copy creative, misrepresent competitor claims, or treat ads as proof that a message converts. Ads show what competitors are willing to test or pay for, not necessarily what works.

## Inputs

Required:

- competitor set and product/category context
- ad examples, landing pages, screenshots, copy, video transcripts, or ad-library links
- your positioning, proof boundary, and target customer

Optional:

- ad platform, format, duration, CTA, offer, and destination for each example
- first-seen/last-seen dates or spend proxies if available
- customer reviews mentioning competitors
- win/loss notes
- current campaign angles

## Process

1. **Set the decision.** Define what the teardown must inform: positioning, pricing page, ad creative, landing page, launch messaging, or objection handling.
2. **Capture evidence.** Record each ad exactly: competitor, platform, format, copy, visual description, offer, CTA, destination, date/source, and landing-page continuity.
3. **Parse the message.** Break each example into audience, trigger, pain, promise, mechanism, proof, objection handling, offer, urgency, and CTA.
4. **Cluster patterns.** Group repeated angles, claims, proof types, creative formats, offers, and audience targets across competitors.
5. **Assess credibility.** Mark which claims are supported, vague, unsupported, or impossible to evaluate from the ad. Do not accept competitor proof claims as facts.
6. **Compare against your truth.** Identify overlap, contradictions, missing proof, stronger/weaker differentiation, and buyer expectations created by the market.
7. **Find openings.** Look for underserved segments, unaddressed objections, sharper use cases, proof gaps competitors leave open, pricing/packaging contrast, and category language worth avoiding or reframing.
8. **Translate into actions.** Convert insights into positioning inputs, test hypotheses, proof needs, page sections, creative angles, and sales objection responses.

## Output

```markdown
# Competitor ad teardown

## Decision context
- Decision informed:
- Competitors reviewed:
- Evidence window/source:

## Ad evidence inventory
| Competitor | Platform/format | Promise | Proof | Offer/CTA | Destination |
|---|---|---|---|---|---|

## Message pattern map
| Pattern | Competitors using it | Evidence examples | Saturation | Notes |
|---|---|---|---|---|

## Credibility assessment
| Claim type | Supported? | Missing evidence | Buyer expectation created |
|---|---|---|---|

## Differentiation opportunities
| Opening | Why competitors leave it open | Our proof needed | Risk |
|---|---|---|---|

## Action translation
| Insight | Positioning input | Page/campaign action | Proof needed |
|---|---|---|---|
```

## Quality check

- Ads are treated as evidence of market messaging, not proof of performance.
- Every teardown row preserves source/context enough for a teammate to verify it.
- Claims are separated into supported, vague, unsupported, and unevaluable.
- Patterns are compared with your positioning and proof boundaries.
- The output ends in decisions, tests, and proof needs rather than a screenshot archive.
- Competitor copy is analyzed, not copied.

## Common failure modes

- Assuming an ad works because it is polished or frequently seen.
- Collecting screenshots without capture context, landing page, offer, or CTA.
- Copying competitor language so closely that differentiation disappears.
- Treating competitor claims as facts when building your own proof.
- Producing a large teardown with no decision or experiment attached.

## Automation path

Feed the resulting openings into `positioning-sprint`, pricing tests, proof generation, and campaign planning. In AICMOHQ, ad-library agents can keep the evidence inventory current and draft teardown updates for approval.

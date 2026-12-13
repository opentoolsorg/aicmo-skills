---
name: proof-case-study-builder
description: Turn customer quotes, metrics, screenshots, sales notes, and before/after stories into permission-aware proof assets, objection mappings, and case-study drafts. Use when marketing claims need credible evidence instead of stronger adjectives.
license: MIT
metadata:
  author: AICMOHQ
  category: conversion
  outputs: [proof-inventory, case-study-asset-pack, objection-proof-map]
  related: [icp-message-mining, positioning-sprint, founder-content-engine]
---

# Proof and case study builder

Convert scattered evidence into reusable proof. The output gives marketing, sales, founder content, lifecycle, and launch work a shared inventory of permission-aware claims and stories.

## When to use

Use this skill when:

- the product has customer wins but proof is scattered across chats, calls, screenshots, and memory
- landing pages, outreach, launches, or sales conversations repeat unsupported claims
- customer quotes exist but lack context, permission status, or a usable story
- the team needs case studies in multiple lengths and formats

Do not use it to invent customer results, hide missing evidence, or publish private customer information without permission.

## Inputs

Required:

- raw evidence: quotes, metrics, screenshots, testimonials, reviews, sales notes, support threads, usage outcomes, or before/after stories
- customer/company attribution and permission state where known
- product claims that currently need proof
- intended proof uses: landing page, outreach, launch, sales, lifecycle, or content

Optional:

- customer segment, use case, size, industry, and maturity
- baseline and after metrics with time windows
- objections the proof should answer
- existing case studies/testimonials
- legal/compliance constraints

## Process

1. **Inventory raw proof.** Collect every piece of evidence in one table with source, customer context, date, metric, quote, screenshot/link, permission state, and sensitivity.
2. **Grade proof strength.** Separate strong evidence (specific customer, measurable result, verifiable context) from directional evidence (private comment, anecdote, internal observation) and weak evidence (generic praise).
3. **Choose the proof jobs.** Map proof to the claims and objections it can support: value, speed, ease, quality, cost saving, revenue impact, risk reduction, implementation, support, or differentiation.
4. **Build before/after stories.** For the strongest evidence, capture the starting workflow, pain, trigger, implementation, outcome, constraint, and what changed. Do not overstate causality.
5. **Create asset variants.** Turn each story into a short quote card, proof paragraph, sales bullet, landing-page section, long case-study outline, founder post angle, and outreach proof line.
6. **Write permission-aware copy.** Use exact attribution only where permission exists. Otherwise anonymize, aggregate, paraphrase carefully, or mark the asset internal-only.
7. **Map proof to funnel surfaces.** Decide where each asset belongs: homepage, pricing, comparison pages, lifecycle emails, launch posts, outreach, sales deck, or onboarding.
8. **Identify proof gaps.** List missing evidence by claim, then design customer interview, usage analysis, benchmark, or case-study follow-up actions.

## Output

```markdown
# Proof inventory and case-study pack

## Claims boundary
- Claims currently made:
- Claims not yet supported:

## Proof inventory
| Evidence | Customer/context | Type | Strength | Permission | Best use | Sensitivity |
|---|---|---|---|---|---|---|

## Objection-proof map
| Objection/claim | Best proof | Gap | Surface |
|---|---|---|---|

## Priority stories
### Story 1: <customer/context>
- Before:
- Trigger:
- Implementation:
- After/result:
- Evidence:
- Permission state:
- Caveat:

## Asset variants
| Asset | Copy | Source proof | Approved use |
|---|---|---|---|

## Proof gaps and follow-ups
| Missing proof | Why it matters | How to earn it | Owner |
|---|---|---|---|
```

## Quality check

- Every proof asset traces back to source evidence.
- Public attribution matches the documented permission state.
- Metrics include context such as baseline, timeframe, or cohort when available.
- Before/after stories avoid claiming causality beyond what the evidence supports.
- Proof is mapped to real objections and funnel surfaces, not stored as a generic quote pile.
- Missing proof becomes an explicit evidence-generation plan.

## Common failure modes

- Treating generic praise like measurable proof.
- Publishing customer names, screenshots, or metrics without confirming permission.
- Rounding or exaggerating results until the claim no longer matches the evidence.
- Writing one long case study but never creating short assets for pages, outreach, and posts.
- Collecting proof once and never refreshing or filling gaps.

## Automation path

Use `icp-message-mining` to capture customer language and `founder-content-engine` to distribute proof ethically. In AICMOHQ, agents can maintain a proof inventory, draft variants, and prepare follow-up questions, while publication remains approval-gated.

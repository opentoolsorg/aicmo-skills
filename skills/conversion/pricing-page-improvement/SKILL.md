---
name: pricing-page-improvement
description: Diagnose pricing-page friction and produce a testable improvement plan across packaging, value metric, plan differentiation, proof, objections, comparison context, and conversion copy. Use when pricing is confusing or conversion evidence points to plan-selection friction.
license: MIT
metadata:
  author: AICMOHQ
  category: conversion
  outputs: [pricing-friction-diagnosis, pricing-page-test-plan, objection-copy-map]
  related: [proof-case-study-builder, positioning-sprint, competitor-ad-teardown]
---

# Pricing page improvement

Improve the pricing page as a decision surface. The output is a diagnosis and test plan, not a cosmetic copy rewrite detached from packaging and buyer objections.

## When to use

Use this skill when:

- prospects understand the product but hesitate at pricing or plan selection
- pricing-page copy, packaging, proof, and objections are inconsistent
- competitors or alternatives create pricing confusion
- the team wants testable improvements rather than random price changes

Do not use it to copy competitor pricing blindly or hide important costs, limits, or tradeoffs.

## Inputs

Required:

- current pricing page copy, plans, prices, limits, and value metric
- target customer segments and primary use cases
- conversion data or qualitative objections where available
- proof assets and claims boundary

Optional:

- competitor pricing and packaging
- win/loss or sales notes
- onboarding activation metric
- expansion, seat, usage, or credit mechanics
- refund/guarantee/free-plan/trial constraints

## Process

1. **Reconstruct the buyer decision.** Write the questions a serious buyer must answer: is this for me, what outcome do I get, which plan fits, what does it cost over time, what is risky, and what happens next.
2. **Audit the value metric.** Assess whether price scales with seats, usage, credits, contacts, revenue, projects, or another measure the customer understands and can predict.
3. **Map plan differentiation.** For each plan, capture who it is for, the outcome it enables, key limits, upgrade trigger, and proof. Identify overlapping or confusing differences.
4. **Diagnose friction.** Classify issues into value clarity, packaging, cost predictability, proof, competitive context, risk reversal, implementation effort, or CTA friction.
5. **Mine objections.** Use sales notes, support questions, customer interviews, reviews, and competitor comparisons to list exact pricing objections in buyer language.
6. **Design proof placement.** Match proof to expensive or risky claims: ROI, time saved, workflow quality, support, migration, security, or outcomes.
7. **Write decision-support copy.** Draft hero framing, plan names/descriptions, feature grouping, comparison explanations, FAQ answers, risk reducers, and CTAs. Keep tradeoffs honest.
8. **Design tests.** Choose a small number of hypotheses with primary metrics, guardrails, required evidence, and implementation effort. Do not test price and packaging and proof all at once unless traffic is too low for isolation.

## Output

```markdown
# Pricing page diagnosis and test plan

## Buyer decision questions
| Question | Current answer quality | Evidence |
|---|---|---|

## Value metric audit
- Current metric:
- Buyer predictability:
- Value alignment:
- Main risk:

## Plan differentiation map
| Plan | Best-fit buyer | Outcome | Key limit | Upgrade trigger | Proof |
|---|---|---|---|---|---|

## Friction diagnosis
| Friction | Evidence | Severity | Root cause | Proposed fix |
|---|---|---|---|---|

## Objection-copy map
| Objection | Buyer language | Answer | Proof | Page placement |
|---|---|---|---|---|

## Pricing page rewrite inputs
- Hero framing:
- Plan description principles:
- FAQ/risk reducers:
- CTA guidance:

## Test backlog
| Hypothesis | Change | Primary metric | Guardrail | Effort | Priority |
|---|---|---|---|---|---|
```

## Quality check

- The diagnosis starts from buyer decision questions, not visual taste.
- Value metric and packaging issues are separated from copy issues.
- Objections use real buyer language where available.
- Proof is matched to specific cost/risk claims.
- Tradeoffs, limits, and cost predictability are honest.
- Tests have hypotheses, metrics, guardrails, and implementation effort.

## Common failure modes

- Rewriting pricing copy while the value metric itself is confusing.
- Making every plan sound like it is for everyone.
- Hiding usage limits, credit burn, implementation effort, or expansion costs until checkout.
- Copying competitor prices without comparing value, cost structure, or buyer expectations.
- Running multiple pricing changes at once and learning nothing.

## Automation path

Use `proof-case-study-builder` to support cost/risk claims and `positioning-sprint` to align the pricing promise. In AICMOHQ, agents can maintain objection maps, draft tests, and monitor competitive pricing changes for human review.

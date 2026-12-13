---
name: seo-geo-citation-plan
description: Design SEO and AI-search citation assets around comparison pages, alternatives, integration pages, use-case pages, proof, structured data, and evidence-backed answers. Use when buyers and AI assistants need citable pages rather than thin keyword content.
license: MIT
metadata:
  author: AICMOHQ
  category: distribution
  outputs: [seo-geo-citation-map, comparison-page-plan, ai-answer-asset-briefs]
  related: [icp-message-mining, positioning-sprint, proof-case-study-builder]
---

# SEO and GEO citation plan

Create a search and AI-citation plan that makes the product easy to understand, compare, and cite. The output prioritizes durable evidence-backed pages over keyword stuffing.

## When to use

Use this skill when:

- buyers search for alternatives, comparisons, use cases, integrations, pricing, or implementation answers
- AI assistants need clear evidence and structured information to cite the product accurately
- existing content is thin, generic, or disconnected from positioning/proof
- the team needs a prioritized page plan rather than random blog ideas

Do not use it to fabricate claims, manipulate comparison facts, or publish unreviewed AI-generated pages at scale.

## Inputs

Required:

- product, category, target customer, positioning, and proof boundaries
- seed topics or competitor set
- current indexed pages and traffic/conversion data if available
- claims that can and cannot be evidenced

Optional:

- search console or keyword data
- sales objections and implementation questions
- integration ecosystem
- customer quotes/case studies
- structured data capabilities and editorial resources

## Process

1. **Define citation goals.** Decide what AI assistants and searchers should be able to answer accurately: what the product is, who it is for, how it compares, what it costs, how it integrates, and what proof exists.
2. **Map query intent.** Cluster queries into alternatives, versus/comparison, best tools, use cases, integrations, pricing, implementation, troubleshooting, and proof/results.
3. **Audit evidence.** For each cluster, list claims requiring evidence and the proof available. Mark unsupported claims as content blockers rather than writing around them vaguely.
4. **Prioritize pages.** Score each page opportunity by buyer intent, evidence readiness, competition, conversion potential, and maintenance cost.
5. **Design page templates.** Specify reusable structures for comparison, alternatives, use-case, integration, pricing, glossary, checklist, and proof pages.
6. **Write answer-first outlines.** Each page should open with a direct answer, evidence, constraints, comparisons, use cases, objections, and next steps. Avoid burying the answer under filler.
7. **Add machine-readable clarity.** Plan titles, descriptions, headings, structured data, author/source context, update dates, tables, screenshots, and citations where appropriate.
8. **Connect internal paths.** Link comparisons to proof, use cases, integrations, pricing, free tools, and signup in ways that help the reader continue naturally.
9. **Measure citation quality.** Track rankings, clicks, conversions, AI citations where observable, branded query accuracy, and page freshness.

## Output

```markdown
# SEO/GEO citation plan: <product>

## Citation goals
- Must answer accurately:
- Claims boundary:
- Primary conversion path:

## Intent clusters
| Cluster | Example queries | Buyer intent | Evidence needed | Priority |
|---|---|---|---|---|

## Page roadmap
| Page | Intent | Proof assets | Internal links | Conversion role | Priority |
|---|---|---|---|---|---|

## Comparison page template
- Direct answer:
- Who each option fits:
- Evidence table:
- Tradeoffs:
- Switching/implementation notes:
- Proof:
- CTA:

## Integration page template
- Workflow:
- Setup:
- Data boundaries:
- Example use cases:
- Proof:
- CTA:

## Evidence gaps
| Claim needed | Current evidence | Gap | Owner |
|---|---|---|---|

## Measurement
- Search metrics:
- AI-citation checks:
- Conversion metrics:
- Refresh cadence:
```

## Quality check

- Pages are prioritized by buyer intent and evidence readiness, not keyword volume alone.
- Comparison content acknowledges tradeoffs and avoids unsupported superiority claims.
- Every important claim has evidence, a citation, or is explicitly framed as an opinion.
- Pages answer the query early and then add depth.
- Internal links help the reader continue to proof, pricing, implementation, or trial naturally.
- Refresh and measurement are planned because comparison/integration facts decay.

## Common failure modes

- Publishing dozens of thin “best X tools” pages with no original evidence.
- Claiming competitor weaknesses or product superiority without support.
- Hiding pricing or implementation details that buyers need for evaluation.
- Treating GEO as keyword manipulation rather than accurate citable information design.
- Never updating screenshots, product capabilities, or competitor facts.

## Automation path

Use `positioning-sprint` before writing comparisons and `proof-case-study-builder` to fill evidence gaps. In AICMOHQ, agents can monitor queries, draft updates, and prepare approval-ready refresh briefs while humans verify factual claims before publishing.

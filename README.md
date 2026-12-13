# AICMO Skills

Portable agent skills for founder-led go-to-market work: positioning, launch, distribution, conversion, and proof. Use them free in any compatible agent, or run them with product memory and approval-first execution through [AICMOHQ](https://aicmohq.com).

This repository follows the portable [Agent Skills](https://github.com/agentskills/agentskills) format: every skill is a directory with a `SKILL.md`, plus optional references, templates, scripts, and assets.

## Quickstart

Install every skill with the portable skills CLI:

```bash
npx skills add opentoolsorg/aicmo-skills --all --full-depth
```

Install one skill into a project:

```bash
npx skills add opentoolsorg/aicmo-skills --skill positioning-sprint
```

If your GitHub CLI supports Agent Skills:

```bash
gh skill install opentoolsorg/aicmo-skills foundation/positioning-sprint --agent codex --scope project
```

Run a skill with AICMOHQ product context and approval-first execution:

```bash
aicmo skills run positioning-sprint \
  --input product="Your product" \
  --input audience="Your best customer" \
  --input outcome="The measurable outcome you create"
```

The raw skills are free. AICMOHQ adds memory, execution, durable artifacts, scheduling, measurement, and publishing approval.

## Why these skills exist

Most GTM prompt packs stop at text generation. These skills are operating procedures: each one turns inputs into a concrete artifact, includes a quality bar, names common failure modes, and links the work into a wider founder-led marketing system.

Use them when you need an agent to do more than write copy: build a positioning brief, plan a launch, mine customer language, design a Reddit motion, turn proof into sales assets, or improve a pricing page.

## Tactical playbook

Short tactical posts live under `playbook/`. They are the human-sized execution notes that pair with the skills:

| Play | Related skill |
| --- | --- |
| [Write one promise before ten headlines](playbook/write-one-promise-before-headlines/README.md) | `positioning-sprint` |
| [Turn one customer quote into five proof assets](playbook/customer-quote-to-proof-assets/README.md) | `proof-case-study-builder` |
| [Use a three-post Reddit warmup before launching](playbook/reddit-warmup-before-launch/README.md) | `reddit-distribution` |
| [Make launch emails feel personal](playbook/personal-launch-emails/README.md) | `launch-email-sequence` |
| [Structure comparison pages for AI search citations](playbook/comparison-pages-for-ai-search/README.md) | `seo-geo-citation-plan` |
| [Convert a feature list into outcome-led copy](playbook/features-to-outcome-copy/README.md) | `positioning-sprint` |

## Skill index

The launch set is 12 execution skills plus `aicmo-gtm-context`, a reusable context pack that makes the other runs more evidence-aware.

### Foundation

| Skill | Artifact it produces |
| --- | --- |
| [`aicmo-gtm-context`](skills/foundation/aicmo-gtm-context/SKILL.md) | Reusable GTM context pack for agents and campaigns |
| [`positioning-sprint`](skills/foundation/positioning-sprint/SKILL.md) | Category, enemy, promise, proof, and message hierarchy |
| [`icp-message-mining`](skills/foundation/icp-message-mining/SKILL.md) | Evidence-backed ICP language map from customer material |

### Launch

| Skill | Artifact it produces |
| --- | --- |
| [`product-hunt-launch`](skills/launch/product-hunt-launch/SKILL.md) | Product Hunt launch runbook and asset checklist |
| [`launch-email-sequence`](skills/launch/launch-email-sequence/SKILL.md) | Five-email launch sequence tied to one conversion action |
| [`community-launch`](skills/launch/community-launch/SKILL.md) | Borrowed-audience launch plan that respects community norms |

### Distribution

| Skill | Artifact it produces |
| --- | --- |
| [`reddit-distribution`](skills/distribution/reddit-distribution/SKILL.md) | Subreddit-specific participation and distribution system |
| [`founder-content-engine`](skills/distribution/founder-content-engine/SKILL.md) | Founder-led content system across proof, process, opinion, and offer |
| [`seo-geo-citation-plan`](skills/distribution/seo-geo-citation-plan/SKILL.md) | Search and AI-answer citation plan with evidence pages |
| [`cold-outreach-personalization`](skills/distribution/cold-outreach-personalization/SKILL.md) | Personalized outreach sequence grounded in observed relevance |

### Conversion

| Skill | Artifact it produces |
| --- | --- |
| [`proof-case-study-builder`](skills/conversion/proof-case-study-builder/SKILL.md) | Proof inventory and reusable case-study assets |
| [`pricing-page-improvement`](skills/conversion/pricing-page-improvement/SKILL.md) | Pricing page diagnosis and test plan |
| [`competitor-ad-teardown`](skills/conversion/competitor-ad-teardown/SKILL.md) | Competitor ad insight brief and counter-positioning angles |

## Quality standard

A skill belongs here only when it is:

- **Artifact-first**: it produces a named decision, brief, template, sequence, or operating plan
- **Evidence-backed**: it asks for customer, market, product, or competitor evidence instead of inventing certainty
- **Agent-executable**: steps are ordered, explicit, and checkable
- **Portable**: no vendor lock-in; useful in Claude Code, Codex, Cursor, Copilot, Devin, and other compatible agents
- **Public-safe**: no secrets, private data, copyrighted dumps, or unsupported claims
- **Connected**: it points to the next workflow instead of ending as an isolated prompt

## Repository contract

Marketplace-visible skills live at `skills/<category>/<skill>/SKILL.md`. Supporting material belongs inside the skill directory. Generated catalog files come from disk and are not hand-edited:

```bash
python3 scripts/check_skills.py
python3 scripts/generate_registry.py
```

`registry.json`, `taxonomy.csv`, and `skills.lock` are generated. CI must pass before release.

## Contributing

Open an issue for a missing skill or a workflow that produced a weak artifact. A good skill request names:

1. the founder/marketer job to be done
2. the input evidence available
3. the artifact the skill should produce
4. the failure mode current agents or prompt packs hit

See [docs/SKILL_AUTHORING.md](docs/SKILL_AUTHORING.md) before adding a skill. Launch and distribution copy lives in [docs/GTM_LAUNCH.md](docs/GTM_LAUNCH.md).

## License

MIT. See [LICENSE](LICENSE).

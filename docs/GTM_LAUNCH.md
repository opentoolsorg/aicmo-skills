# GTM launch kit

Use this file when launching `opentoolsorg/aicmo-skills` and the AICMOHQ skills hub. Keep the artifact first, then the product.

## Launch promise

Free, portable GTM operating procedures for agents: install them in Claude Code, Codex, Cursor, Copilot, Devin, or run them with product memory and approval-first execution through AICMOHQ.

## Proof assets to capture

Before posting, capture these in order:

1. Dense hub screenshot: `/skills/` plus `/tools/` visible in one viewport
2. Terminal recording: `aicmo skills list` then `aicmo skills run positioning-sprint --dry-run`
3. Artifact screenshot: the positioning brief or proof asset produced by a real run
4. GitHub screenshot: public repo skill folders and validation green
5. Mobile screenshot: `/skills/` and one skill detail page
6. Short video: install one skill, open it, run it, show the output artifact

Do not post only a feature list. The post works when the viewer can see the artifact they get in the first two seconds.

## Launch copy

### X/Twitter post

```text
founders thank me later

I made a free public GTM skills repo for AI agents:

- 12 execution skills for positioning, launch, Reddit, outreach, proof, pricing, and competitor teardown
- 6 tactical playbook posts
- portable SKILL.md files for Claude Code, Codex, Cursor, Copilot, Devin, etc.
- runnable through the AICMO CLI

No signup needed for the skills.

Repo: https://github.com/opentoolsorg/aicmo-skills
Hub: https://aicmohq.com/skills/
```

### Short reply with install command

```text
Install all of them:

npx skills add opentoolsorg/aicmo-skills --all --full-depth

Or run one with product context:

aicmo skills run positioning-sprint \
  --input product="Your product" \
  --input audience="Your best customer" \
  --input outcome="The measurable outcome you create"
```

### LinkedIn post

```text
We open-sourced the first AICMO GTM skills library.

The problem with most marketing prompt packs is that they stop at generated text. These are operating procedures for agents: each skill turns evidence into a concrete artifact, includes a quality checklist, and names the failure modes to avoid.

The v0.1 set covers:

- positioning and ICP message mining
- Product Hunt, community, and launch email execution
- Reddit distribution, founder-led content, SEO/AI-search citation planning, and cold outreach personalization
- proof assets, pricing page improvement, and competitor ad teardown

Everything is free and portable as Agent Skills markdown. AICMOHQ is the optional execution layer when you want the same skills run with product memory, scheduling, durable artifacts, and approval-first publishing.

Repo: https://github.com/opentoolsorg/aicmo-skills
Hub: https://aicmohq.com/skills/
```

### Product Hunt-style first comment

```text
We built this because founders do not need another folder of prompts. They need repeatable GTM work an agent can execute without inventing evidence.

The public repo is intentionally small: 12 execution skills plus a reusable GTM context pack. Each one produces a named artifact and a quality checklist. The hub adds tactical playbook posts and free browser tools so people can use the system before they ever touch the paid product.

I would especially love feedback on two things:

1. Which GTM workflow should become a skill next?
2. Which existing skill produces the weakest artifact when you run it?
```

## Distribution order

1. Publish the GitHub release first so the repo is stable.
2. Post the X/Twitter artifact screenshot with the repo link.
3. Post the terminal/video proof as a reply within the first hour.
4. Share the LinkedIn post the same day.
5. Seed in founder, SaaS, AI-agent, Claude Code, Codex, indie hacker, and marketing communities only where self-promotion is allowed.
6. Open GitHub issues asking for missing workflows. Reply publicly and credit contributors when their requested skill ships.
7. Publish one tactical playbook post every two days for two weeks, each linking to one skill and one free tool.

## Measurement

Track these weekly:

- GitHub stars, forks, watchers, issues, and contributors
- `registry.json` CDN fetches if available through downstream telemetry
- CLI adoption after npm release: downloads and command errors
- hub visits to `/skills/`, `/playbook/`, `/tools/`, and paid signup conversion
- artifact quality feedback: issues that say the output was generic, missing evidence, or operationally useless

Do not optimize for skill count until the first 12 consistently produce strong artifacts.

## v0.2 candidates

Choose based on user issues, not internal preference:

- webinar or founder-led event launch
- partner co-marketing play
- lifecycle onboarding email audit
- landing page evidence audit
- comparison page writer
- customer interview synthesis
- sales-call proof mining
- community listening digest

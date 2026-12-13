---
name: community-launch
description: Plan a borrowed-audience launch across communities with fit scoring, norm mapping, warmup participation, native assets, conversion capture, and follow-up. Use when launching through Reddit, Slack, Discord, forums, newsletters, or niche communities without spamming them.
license: MIT
metadata:
  author: AICMOHQ
  category: launch
  outputs: [community-launch-map, participation-plan, native-launch-assets]
  related: [reddit-distribution, product-hunt-launch, founder-content-engine]
---

# Community launch

Create a launch plan for places where trust already exists. The goal is to earn attention through relevance and participation, then convert it into users, feedback, and owned audience.

## When to use

Use this skill when:

- the product lacks a large owned audience and needs borrowed distribution
- specific communities already discuss the problem the product solves
- the team is tempted to paste the same launch post everywhere
- community norms, moderator rules, or trust dynamics matter

Do not use it for astroturfing, fake accounts, coordinated manipulation, or spam.

## Inputs

Required:

- product, audience, promise, and proof
- candidate communities or audience watering holes
- launch goal and conversion action
- current founder/team participation history

Optional:

- community rules and moderator guidance
- examples of posts that performed well or poorly
- customer communities already available
- partner/community relationships
- asset formats each community prefers

If the team has no participation history, make warmup part of the plan instead of pretending it exists.

## Process

1. **Map communities.** List subreddits, Slack/Discord groups, forums, newsletters, professional groups, open-source communities, and niche watering holes where the target customer already discusses the problem.
2. **Score fit.** Rate each community for audience fit, problem intensity, self-promotion tolerance, content format, access cost, and trust requirement.
3. **Read the norms.** Capture rules, recurring post types, tone, taboos, moderator expectations, proof requirements, and what gets removed or ignored.
4. **Design participation before promotion.** Define useful comments, teardown posts, templates, benchmarks, or founder lessons that can stand alone without a product pitch.
5. **Customize the launch artifact.** For each selected community, adapt the story, asset format, evidence, and ask. A community post is not a resized press release.
6. **Choose the conversion capture.** Decide whether the post leads to a useful resource, demo, waitlist, free tool, email reply, or product signup. Match the ask to community trust level.
7. **Plan live engagement.** Assign who answers comments, how quickly, what evidence they use, and how criticism or skepticism is handled.
8. **Plan the tail.** Convert objections, questions, and feedback into follow-up posts, product fixes, proof assets, direct conversations, and email capture where appropriate.

## Output

```markdown
# Community launch plan: <product>

## Goal and boundary
- Primary outcome:
- Conversion action:
- Communities excluded and why:

## Community map
| Community | Audience fit | Problem intensity | Norm/risk | Format | Priority |
|---|---:|---:|---|---|---|

## Norms notes
### <community>
- Rules:
- What works:
- What fails:
- Proof expected:

## Warmup participation plan
| Community | Useful contribution | Owner | Timing |
|---|---|---|---|

## Native launch assets
| Community | Angle | Asset format | Evidence | Ask |
|---|---|---|---|---|

## Live engagement plan
- First-response owner:
- Response time target:
- Skepticism handling:
- Escalation path:

## Conversion and tail
- Capture path:
- Follow-up posts:
- Feedback loop:
- Owned-audience path:
```

## Quality check

- Communities are selected by evidence of audience/problem fit, not only size.
- Norms and moderator expectations are documented before copy is written.
- Warmup participation is real and useful.
- Every launch asset is adapted to the community rather than duplicated.
- The conversion ask matches the trust level of the community.
- The plan includes follow-up after the initial post.

## Common failure modes

- Treating communities as distribution channels rather than places with people and norms.
- Using one launch post everywhere with minor wording changes.
- Pretending to be an uninvolved user or hiding founder affiliation.
- Driving traffic to a generic landing page that does not continue the post’s promise.
- Disappearing after posting instead of answering questions and criticism.

## Automation path

Connect this plan to `reddit-distribution` when Reddit is a core channel and to `founder-content-engine` for the follow-up content loop. In AICMOHQ, use listening and drafting agents to prepare options, but keep community posting human-approved.

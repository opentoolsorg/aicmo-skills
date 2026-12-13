---
name: product-hunt-launch
description: Plan a Product Hunt launch as an operating runbook: goals, proof assets, supporter coordination, launch-day sequence, and post-launch conversion. Use when a maker or founder is preparing Product Hunt instead of improvising launch day.
license: MIT
metadata:
  author: AICMOHQ
  category: launch
  outputs: [launch-runbook, asset-checklist, launch-day-timeline]
  related: [community-launch, launch-email-sequence, proof-case-study-builder]
---

# Product Hunt launch

Turn Product Hunt from a one-day gamble into a prepared operating loop. The output is a concrete runbook covering what happens before, during, and after launch day.

## When to use

Use this skill when:

- a Product Hunt launch is planned or being seriously considered
- the team has product proof but no coordinated launch runbook
- assets, supporter outreach, launch-day roles, or follow-up are scattered
- a previous launch got attention but did not convert into users, feedback, or owned audience

Do not use it as a guarantee of ranking. Product Hunt outcomes depend on product fit, timing, community response, and execution quality.

## Inputs

Required:

- product name, category, promise, and target customer
- launch goal: signups, feedback, attention, waitlist, sales, or investor/partner visibility
- launch date window and team availability
- proof assets: demo, screenshots, customer evidence, metrics, or a strong product story

Optional:

- existing audience size by channel
- supporter/customer/advisor list
- hunter or maker relationships
- previous launch analytics
- onboarding activation metric and signup funnel state

If proof is weak, say so and make proof preparation part of the runbook.

## Process

1. **Define the launch job.** Choose one primary outcome. A launch cannot optimize equally for signups, feedback, sales, backlinks, and awareness.
2. **Audit readiness.** Check whether the landing page, signup, activation, analytics, support, and proof assets can handle attention. Mark launch blockers separately from nice-to-have polish.
3. **Write the product story.** Compress the positioning into a simple maker narrative: why now, who it helps, what is different, and what proof exists.
4. **Build the asset inventory.** Specify tagline, description, first comment, screenshots, demo video, GIF, thumbnail, landing page, launch email, social posts, and community posts. Give each asset an owner and deadline.
5. **Design the supporter motion.** Segment customers, users, friends, investors, partners, communities, and followers. Prepare personal messages; do not script fake enthusiasm or ask for blind upvotes.
6. **Sequence launch day.** Create an hour-by-hour operating plan for publish time, first comment, social posts, founder replies, support coverage, issue escalation, and measurement checkpoints.
7. **Plan conversion.** Decide where visitors land, what the first win is, how signups are onboarded, and which high-intent visitors receive personal follow-up.
8. **Plan the 72-hour tail.** Turn questions, objections, reviews, and feedback into posts, proof, product fixes, outreach, and lifecycle follow-up.
9. **Run a pre-mortem.** List the most likely failure modes and assign prevention or response before launch.

## Output

```markdown
# Product Hunt launch runbook: <product>

## Launch job
- Primary outcome:
- Secondary outcome:
- Explicit non-goals:

## Readiness audit
| Area | State | Blocker? | Owner | Fix by |
|---|---|---|---|---|

## Product story
- Why now:
- Who it helps:
- Costly alternative:
- Proof:

## Asset checklist
| Asset | Owner | Deadline | Status | Link |
|---|---|---|---|---|

## Supporter plan
| Segment | Relationship | Message angle | Ask | Owner |
|---|---|---|---|---|

## Launch-day timeline
| Time | Action | Owner | Success signal |
|---|---|---|---|

## Conversion path
- Landing promise:
- First win:
- High-intent follow-up:
- Measurement:

## 72-hour tail
- Feedback to answer:
- Content to publish:
- Product fixes:
- Outreach targets:

## Pre-mortem
| Failure | Likelihood | Prevention | Response |
|---|---|---|---|
```

## Quality check

- One primary launch outcome is chosen and non-goals are explicit.
- Readiness issues are divided into launch blockers and optional polish.
- Every critical asset has an owner, deadline, and status.
- Supporter outreach is personal and does not instruct people to misrepresent their opinion.
- Launch day includes reply coverage, issue escalation, and measurement, not just posting.
- The plan continues after launch day with feedback, proof capture, onboarding, and follow-up.

## Common failure modes

- Treating upvotes as the goal instead of a possible distribution mechanism.
- Preparing promotional assets while signup or activation is broken.
- Sending identical copy-paste messages to every supporter.
- Letting the founder answer comments reactively without a source of truth.
- Ending the plan at midnight instead of converting attention into users and learning.

## Automation path

Feed the runbook into `launch-email-sequence`, community launch planning, proof capture, lifecycle onboarding, and founder-led social posts. In AICMOHQ, turn each recurring task into approval-gated agent work while keeping publish decisions human-reviewed.

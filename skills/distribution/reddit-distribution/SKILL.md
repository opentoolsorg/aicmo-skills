---
name: reddit-distribution
description: Build an evidence-led Reddit distribution plan with subreddit fit scoring, warm-up participation, post formats, comment strategy, conversion capture, and measurement. Use when Reddit is a real customer watering hole and the team must contribute without spamming.
license: MIT
metadata:
  author: AICMOHQ
  category: distribution
  outputs: [reddit-distribution-map, warmup-participation-plan, post-comment-system]
  related: [community-launch, icp-message-mining, founder-content-engine]
---

# Reddit distribution

Turn Reddit from a risky promotional channel into an evidence-led research and distribution system. The output tells the team where to participate, what to contribute, when product mention is appropriate, and how to measure learning.

## When to use

Use this skill when:

- target customers already discuss the problem on Reddit
- the team needs research, feedback, early users, or launch support from Reddit
- previous Reddit posts were ignored, removed, or felt promotional
- founder/team accounts need a credible participation plan

Do not use it for vote manipulation, fake accounts, astroturfing, or mass posting.

## Inputs

Required:

- product, target customer, problem, promise, and proof
- founder/team Reddit account age, karma, and participation history
- candidate subreddits or search terms
- conversion goal: feedback, signup, waitlist, demo, reply, or learning

Optional:

- customer language from interviews/reviews
- competitor or category subreddit examples
- existing posts/comments and their outcomes
- free tools, templates, benchmarks, or teardown assets that can be shared
- constraints on self-promotion or affiliate/brand disclosure

## Process

1. **Mine the customer problem.** Use customer language to list exact pains, triggers, objections, workarounds, and desired outcomes people discuss in public.
2. **Discover subreddits.** Start with obvious category subreddits, adjacent problem communities, tool communities, founder communities, local/professional niches, and search results for customer-language phrases.
3. **Score fit.** Rate audience fit, problem intensity, promotional tolerance, moderation strictness, post format fit, and evidence required. Separate research communities from launch communities.
4. **Read the room.** For each priority subreddit, capture rules, flair, recurring threads, top post patterns, common objections, moderator behavior, and examples of accepted vendor participation.
5. **Design warm-up.** Plan useful comments, answers, teardown posts, templates, and non-promotional lessons before any product mention. Use real founder identity and relevant experience.
6. **Choose post plays.** Select formats such as problem teardown, benchmark, free tool, founder lesson, comparison, build-in-public update, or direct feedback request. Match each format to subreddits where it belongs.
7. **Design product mentions.** Decide when product mention is transparent, relevant, and allowed. Prepare a short disclosure and a non-sales explanation of why the product exists.
8. **Plan comments.** Treat comments as distribution. Prepare response paths for skepticism, alternatives, implementation questions, feature requests, and negative feedback.
9. **Measure.** Track saves, quality comments, profile visits, click-through, signups, feedback calls, objections, and subreddit-specific learning rather than upvotes alone.

## Output

```markdown
# Reddit distribution system: <product>

## Customer language
- Pain phrases:
- Trigger phrases:
- Objections:
- Desired outcomes:

## Subreddit fit map
| Subreddit | Audience fit | Problem intensity | Promo tolerance | Format fit | Priority |
|---|---:|---:|---:|---:|---|

## Norms notes
### <subreddit>
- Rules:
- Accepted formats:
- Proof expected:
- Removal risks:

## Warm-up plan
| Subreddit | Useful contribution | Type | Owner | Timing |
|---|---|---|---|---|

## Post plays
| Play | Subreddits | Required proof | Product mention? | Success signal |
|---|---|---|---|---|

## Comment operating system
| Situation | Response principle | Example move |
|---|---|---|

## Measurement
- Distribution metrics:
- Learning metrics:
- Conversion metrics:
- Stop/iterate rules:
```

## Quality check

- Subreddits are selected by customer/problem fit, not size alone.
- Warm-up contributions are useful without requiring a click.
- Founder identity and product affiliation are transparent when relevant.
- Product mentions are delayed, contextual, and allowed by community norms.
- Comment handling is planned, especially skepticism and alternatives.
- Measurement values learning and qualified conversion, not only upvotes.

## Common failure modes

- Dropping a launch post into subreddits with no participation history.
- Hiding affiliation or using fake social proof.
- Copying one post across unrelated communities.
- Treating critical comments as threats instead of high-value research.
- Measuring success by upvotes while ignoring removal, replies, signups, and objections.

## Automation path

Connect the system to `community-launch` for coordinated launches and `icp-message-mining` for customer language. In AICMOHQ, use listening and drafting agents to surface opportunities and draft replies, but require human approval before posting or commenting.

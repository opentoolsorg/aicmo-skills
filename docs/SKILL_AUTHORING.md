# Skill authoring

Write skills as operating procedures, not prompt collections. The reader is an agent that must produce a useful artifact under uncertainty.

## Structure

Each skill lives at `skills/<category>/<skill>/SKILL.md`. Use lowercase hyphenated directory names. Keep supporting material beside it:

```text
skill-name/
├── SKILL.md
├── references/
├── templates/
├── scripts/
└── assets/
```

`SKILL.md` must contain these sections in this order:

1. `## When to use`
2. `## Inputs`
3. `## Process`
4. `## Output`
5. `## Quality check`
6. `## Common failure modes`

## Writing rules

- Start with the job and the artifact, not the cleverness of the prompt.
- Ask only for inputs that change the output.
- Say what evidence is required, what is optional, and what the agent must mark as unknown.
- Make steps ordered and checkable. Each step should end in a decision or artifact.
- Prefer positive instructions over lists of prohibitions.
- Put long examples, source lists, or templates in `references/` or `templates/` when only some runs need them.
- Name failure modes as observable behavior, not vague quality complaints.
- Cite source types, not copied proprietary text. Do not paste large third-party content into the repo.
- Keep the portable skill free of AICMOHQ-specific requirements. Put automation as an optional final step.

## Frontmatter contract

```yaml
---
name: positioning-sprint
description: What the skill does and the trigger conditions. Include the artifact and the situations where it should activate.
license: MIT
metadata:
  author: AICMOHQ
  category: foundation
  outputs: [positioning-brief, message-map]
  related: [icp-message-mining, proof-case-study-builder]
---
```

`name` must match the directory. `metadata.category` must match the parent category.

## Validation

Run before committing:

```bash
python3 scripts/check_skills.py
python3 scripts/generate_registry.py
```

Commit the generated `registry.json`, `taxonomy.csv`, and `skills.lock` with the skill change.

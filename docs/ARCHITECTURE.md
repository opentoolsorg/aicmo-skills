# Architecture

## Canonical objects

The canonical content object is a skill directory under `skills/<category>/<skill>/`. `SKILL.md` is required. Support files live beside it so agents can progressively disclose only the material relevant to the current branch.

## Progressive disclosure

1. Discovery: frontmatter `name` and `description`
2. Activation: `SKILL.md` process and output contract
3. Execution: references, templates, scripts, and assets loaded only when needed

## Generated catalogs

`registry.json`, `taxonomy.csv`, and `skills.lock` are derived from disk. Do not hand-edit them.

- `registry.json` feeds websites, CLIs, and agent registries
- `taxonomy.csv` gives humans a spreadsheet-friendly catalog
- `skills.lock` verifies file integrity with SHA-256

## Public and product boundary

The public repo is portable and free. AICMOHQ may consume the same registry to run skills with product memory, credentials, scheduling, and publishing approval. Product-specific behavior must not be required for a public skill to work.

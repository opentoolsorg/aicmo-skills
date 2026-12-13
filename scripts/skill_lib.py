from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"


def parse_frontmatter(text: str, path: Path) -> dict:
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    raw = text[4:end]
    data: dict[str, object] = {}
    current_key: str | None = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and current_key:
            parent = data.setdefault(current_key, {})
            if not isinstance(parent, dict):
                raise ValueError(f"{path}: invalid nested metadata for {current_key}")
            nested = line.strip()
            if ":" not in nested:
                raise ValueError(f"{path}: invalid nested metadata line: {line}")
            key, value = nested.split(":", 1)
            parent[key.strip()] = parse_scalar(value.strip())
            continue
        if ":" not in line:
            raise ValueError(f"{path}: invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        current_key = key.strip()
        value = value.strip()
        if value:
            data[current_key] = parse_scalar(value)
        else:
            data[current_key] = {}
    return data


def parse_scalar(value: str):
    value = value.strip()
    if value in {"true", "false"}:
        return value == "true"
    if value.startswith("[") and value.endswith("]"):
        inside = value[1:-1].strip()
        return [] if not inside else [item.strip().strip('"\'') for item in inside.split(",")]
    return value.strip('"\'')


def body_text(text: str) -> str:
    end = text.find("\n---\n", 4)
    return text[end + 5 :] if end != -1 else text


def skill_files() -> list[Path]:
    return sorted(SKILLS_ROOT.glob("*/*/SKILL.md"))


def skill_record(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    meta = parse_frontmatter(text, path)
    rel = path.relative_to(ROOT)
    parts = rel.parts
    return {
        "id": meta.get("name"),
        "path": str(rel.parent),
        "category": parts[1],
        "slug": parts[2],
        "meta": meta,
        "body": body_text(text),
        "sha256_file": path,
    }


def validate_skill(record: dict) -> list[str]:
    errors: list[str] = []
    meta = record["meta"]
    path = record["sha256_file"]
    name = meta.get("name")
    description = meta.get("description")
    if not isinstance(name, str) or not name:
        errors.append(f"{path}: missing name")
    elif name != record["slug"]:
        errors.append(f"{path}: name {name!r} must match directory {record['slug']!r}")
    elif not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append(f"{path}: invalid skill name {name!r}")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{path}: missing description")
    elif len(description) > 1024:
        errors.append(f"{path}: description exceeds 1024 characters")
    required_sections = [
        "## When to use",
        "## Inputs",
        "## Process",
        "## Output",
        "## Quality check",
        "## Common failure modes",
    ]
    body = record["body"]
    for section in required_sections:
        if section not in body:
            errors.append(f"{path}: missing section {section}")
    metadata = meta.get("metadata")
    if not isinstance(metadata, dict):
        errors.append(f"{path}: metadata must be a mapping")
    else:
        if metadata.get("category") != record["category"]:
            errors.append(f"{path}: metadata.category must be {record['category']!r}")
        for required in ["outputs", "related"]:
            if required not in metadata:
                errors.append(f"{path}: metadata.{required} missing")
    return errors

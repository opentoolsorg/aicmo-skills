#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from skill_lib import ROOT, skill_files, skill_record, validate_skill


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    records = []
    errors = []
    for path in skill_files():
        record = skill_record(path)
        errors.extend(validate_skill(record))
        records.append(record)
    if errors:
        for error in errors:
            print(error)
        return 1

    generated_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    skills = []
    for record in records:
        meta = record["meta"]
        metadata = meta.get("metadata", {})
        skills.append({
            "id": record["id"],
            "name": record["id"],
            "path": record["path"],
            "category": record["category"],
            "description": meta.get("description"),
            "license": meta.get("license", "MIT"),
            "outputs": metadata.get("outputs", []),
            "related": metadata.get("related", []),
            "source": {
                "repo": "opentoolsorg/aicmo-skills",
                "path": f"{record['path']}/SKILL.md",
                "rawUrl": f"https://raw.githubusercontent.com/opentoolsorg/aicmo-skills/main/{record['path']}/SKILL.md",
                "githubUrl": f"https://github.com/opentoolsorg/aicmo-skills/blob/main/{record['path']}/SKILL.md",
            },
        })

    registry = {
        "version": 1,
        "generatedAt": generated_at,
        "skillCount": len(skills),
        "categories": sorted({s["category"] for s in skills}),
        "skills": skills,
    }
    (ROOT / "registry.json").write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")

    with (ROOT / "taxonomy.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "category", "path", "description", "outputs"])
        for skill in skills:
            writer.writerow([skill["id"], skill["category"], skill["path"], skill["description"], ";".join(skill["outputs"])])

    lock_entries = []
    for path in sorted(ROOT.glob("skills/*/*/**/*")) + sorted(ROOT.glob("skills/*/*/SKILL.md")):
        if path.is_file():
            rel = path.relative_to(ROOT).as_posix()
            lock_entries.append({"path": rel, "sha256": sha256(path)})
    # De-duplicate because SKILL.md matches both glob shapes.
    unique = {entry["path"]: entry for entry in lock_entries}
    lock = {
        "version": 1,
        "generatedAt": generated_at,
        "algorithm": "sha256",
        "files": [unique[key] for key in sorted(unique)],
    }
    (ROOT / "skills.lock").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    print(f"generated registry.json, taxonomy.csv, skills.lock for {len(skills)} skills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

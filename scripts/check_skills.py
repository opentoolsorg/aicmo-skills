#!/usr/bin/env python3
from __future__ import annotations

import sys

from skill_lib import skill_files, skill_record, validate_skill


def main() -> int:
    files = skill_files()
    if not files:
        print("No skills found", file=sys.stderr)
        return 1
    errors: list[str] = []
    seen: set[str] = set()
    for path in files:
        record = skill_record(path)
        sid = str(record["id"])
        if sid in seen:
            errors.append(f"{path}: duplicate skill id {sid}")
        seen.add(sid)
        errors.extend(validate_skill(record))
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"ok: {len(files)} skills valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

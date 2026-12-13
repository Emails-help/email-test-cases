#!/usr/bin/env python3
"""Check cases.json and keep the README's case index in step with it.

Run from the repository root:  python3 scripts/validate.py
Exits non-zero and lists every problem if anything is wrong.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = ("id", "title", "input", "expected", "reference")
ID_PATTERN = re.compile(r"^[A-Z]+-\d{3}$")


def main() -> int:
    problems: list[str] = []
    try:
        cases = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))
    except ValueError as exc:
        print(f"cases.json is not valid JSON: {exc}")
        return 1

    if not isinstance(cases, list) or not cases:
        print("cases.json must be a non-empty list of cases")
        return 1

    seen: set[str] = set()
    for index, case in enumerate(cases):
        label = case.get("id", f"case #{index + 1}") if isinstance(case, dict) else f"case #{index + 1}"
        if not isinstance(case, dict):
            problems.append(f"{label}: must be an object")
            continue
        for field in REQUIRED:
            if field not in case or case[field] in ("", None, {}, []):
                problems.append(f"{label}: missing `{field}`")
        if not ID_PATTERN.match(str(case.get("id", ""))):
            problems.append(f"{label}: id must look like MX-001")
        if case.get("id") in seen:
            problems.append(f"{label}: duplicate id")
        seen.add(case.get("id"))
        if not str(case.get("reference", "")).startswith("https://"):
            problems.append(f"{label}: reference must be an https:// link to the primary source")
        if not isinstance(case.get("input"), dict):
            problems.append(f"{label}: `input` must be an object")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    rows = {
        m.group(1): (m.group(2), m.group(3).strip(), m.group(4).strip())
        for m in re.finditer(r"^\| \[([A-Z]+-\d{3})\]\(([^)]+)\) \| ([^|]+) \| (.+?) \|$", readme, re.M)
    }
    for case in cases:
        if not isinstance(case, dict) or "id" not in case:
            continue
        row = rows.pop(case["id"], None)
        if row is None:
            problems.append(f"{case['id']}: not listed in the README case index")
            continue
        link, title, expected = row
        if link != case.get("reference"):
            problems.append(f"{case['id']}: README links {link}, cases.json cites {case.get('reference')}")
        if title != case.get("title"):
            problems.append(f"{case['id']}: README title differs from cases.json")
        if expected != case.get("expected"):
            problems.append(f"{case['id']}: README expected answer differs from cases.json")
    for extra in rows:
        problems.append(f"{extra}: in the README case index but not in cases.json")

    if problems:
        print(f"{len(problems)} problem(s):")
        for problem in problems:
            print("  " + problem)
        return 1

    print(f"{len(cases)} case(s) valid; README index matches.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

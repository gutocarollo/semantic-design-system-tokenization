#!/usr/bin/env python3
"""Validate the self-contained semantic tokenization skill package."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REFERENCE_RE = re.compile(
    r"(?<![\w/])("
    r"references/[A-Za-z0-9_.\-/]+\.md"
    r"|examples/[A-Za-z0-9_.\-/]+\.(?:json|html|css|md)"
    r"|templates/[A-Za-z0-9_.\-/]+\.(?:template|example)\.(?:json|md|html|css)"
    r")"
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", type=Path)
    args = parser.parse_args()
    root = args.skill_dir.resolve()
    errors: list[str] = []

    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        errors.append("SKILL.md is missing.")
        skill_text = ""
    else:
        skill_text = skill_path.read_text(encoding="utf-8")
        if not skill_text.startswith("---\n"):
            errors.append("SKILL.md has no YAML frontmatter.")
        if "\nname: semantic-design-system-tokenization\n" not in skill_text:
            errors.append("SKILL.md name is missing or inconsistent.")
        if "\ndescription:" not in skill_text:
            errors.append("SKILL.md description is missing.")

    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        errors.append("manifest.json is missing.")
    else:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest.get("name") != "semantic-design-system-tokenization":
                errors.append("manifest.json name is inconsistent.")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid manifest.json: {exc}")

    reference_files = sorted((root / "references").glob("*.md"))
    if len(reference_files) < 15:
        errors.append(f"Expected at least 15 reference files; found {len(reference_files)}.")

    markdown_files = [skill_path, *reference_files]
    for path in markdown_files:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for relative in REFERENCE_RE.findall(text):
            candidate = root / relative.rstrip(".,;:)")
            if not candidate.exists():
                errors.append(f"Broken local reference in {path.name}: {relative}")

    json_files = sorted((root / "templates").glob("*.json"))
    json_files += sorted((root / "examples").glob("*.json"))
    if len(json_files) < 5:
        errors.append(f"Expected at least 5 JSON examples/templates; found {len(json_files)}.")
    for path in json_files:
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid JSON {path.relative_to(root)}: {exc}")

    script_files = sorted((root / "scripts").glob("*.py"))
    if len(script_files) < 3:
        errors.append(f"Expected at least 3 scripts; found {len(script_files)}.")
    for path in script_files:
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except (OSError, SyntaxError) as exc:
            errors.append(f"Python compile failed for {path.name}: {exc}")

    result = {
        "ok": not errors,
        "skill": str(root),
        "referenceFiles": len(reference_files),
        "jsonFiles": len(json_files),
        "scripts": len(script_files),
        "errors": errors,
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())

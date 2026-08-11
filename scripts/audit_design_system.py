#!/usr/bin/env python3
"""Read-only design-system inventory for a current tree and optional baseline."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any


SOURCE_EXTENSIONS = {
    ".css",
    ".html",
    ".js",
    ".jsx",
    ".mjs",
    ".scss",
    ".svelte",
    ".ts",
    ".tsx",
    ".vue",
}
DEFAULT_SCAN_ROOTS = ("templates", "apps", "src", "theme/static_src")
SKIP_DIRS = {
    ".git",
    ".venv",
    "dist",
    "migrations",
    "node_modules",
    "staticfiles",
    "vendor",
}
RAW_COLOR_RE = re.compile(
    r"(?<![\w-])#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})(?![0-9a-fA-F])"
    r"|\b(?:rgb|rgba|hsl|hsla|oklab|oklch|lab|lch|color)\s*\(",
    re.IGNORECASE,
)
PALETTE_UTILITY_RE = re.compile(
    r"\b(?:bg|text|border|ring|outline|fill|stroke|from|via|to)-"
    r"(?:slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|"
    r"emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose)-"
    r"\d{2,3}(?:/\d{1,3})?\b"
)
VAR_RE = re.compile(r"\bvar\(\s*--[-a-zA-Z0-9_]+")
CUSTOM_PROPERTY_RE = re.compile(r"^\s*--[-a-zA-Z0-9_]+\s*:", re.MULTILINE)
MARKERS = {
    "buttonElements": re.compile(r"<button\b", re.IGNORECASE),
    "h1Elements": re.compile(r"<h1\b", re.IGNORECASE),
    "classifiedControls": re.compile(r"\bdata-ds-control\s*="),
    "canonicalButtonMarkers": re.compile(r"\bds-button\b"),
    "pageHeaderTitleMarkers": re.compile(r"\bds-page-header__title\b"),
    "toggleMarkers": re.compile(r"\bds-toggle\b"),
}


def iter_source_files(root: Path) -> list[Path]:
    selected: list[Path] = []
    existing_roots = [root / item for item in DEFAULT_SCAN_ROOTS if (root / item).exists()]
    if not existing_roots:
        existing_roots = [root]
    for scan_root in existing_roots:
        for path in scan_root.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in SOURCE_EXTENSIONS:
                continue
            if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
                continue
            selected.append(path)
    return sorted(set(selected))


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return ""


def token_stats(root: Path) -> dict[str, Any]:
    stats: Counter[str] = Counter()
    files: list[str] = []

    def visit(value: Any) -> None:
        if isinstance(value, dict):
            if "$value" in value:
                stats["tokenObjects"] += 1
                token_value = value["$value"]
                if isinstance(token_value, str) and RAW_COLOR_RE.search(token_value):
                    stats["literalColorValues"] += 1
                if isinstance(token_value, str) and re.fullmatch(r"\{[^{}]+\}", token_value):
                    stats["aliasValues"] += 1
                if isinstance(token_value, dict) and "colorSpace" in token_value:
                    stats["objectColorValues"] += 1
                if "$type" in value:
                    stats["explicitTypes"] += 1
                if isinstance(value.get("$description"), str) and value["$description"].strip():
                    stats["descriptions"] += 1
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    token_dir = root / "tokens"
    if token_dir.exists():
        for path in sorted(token_dir.rglob("*.json")):
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError, OSError):
                stats["invalidJsonFiles"] += 1
                continue
            files.append(str(path.relative_to(root)))
            visit(payload)
    return {"files": files, **dict(sorted(stats.items()))}


def generated_css_stats(root: Path) -> dict[str, Any]:
    candidates = [
        root / "theme/static/css/themes",
        root / "static/css/themes",
        root / "dist/themes",
    ]
    css_files: list[Path] = []
    for candidate in candidates:
        if candidate.exists():
            css_files.extend(candidate.rglob("*.css"))
    colors: list[str] = []
    declarations = 0
    for path in sorted(set(css_files)):
        text = read_text(path)
        colors.extend(match.group(0).lower() for match in RAW_COLOR_RE.finditer(text))
        declarations += len(CUSTOM_PROPERTY_RE.findall(text))
    return {
        "files": len(set(css_files)),
        "rawColorOccurrences": len(colors),
        "uniqueRawColors": len(set(colors)),
        "customPropertyDeclarations": declarations,
    }


def analyze(root: Path) -> dict[str, Any]:
    root = root.resolve()
    files = iter_source_files(root)
    counts: Counter[str] = Counter()
    raw_by_file: Counter[str] = Counter()
    palette_by_file: Counter[str] = Counter()

    for path in files:
        text = read_text(path)
        relative = str(path.relative_to(root))
        raw_count = len(RAW_COLOR_RE.findall(text))
        palette_count = len(PALETTE_UTILITY_RE.findall(text))
        if raw_count:
            raw_by_file[relative] = raw_count
        if palette_count:
            palette_by_file[relative] = palette_count
        counts["rawColorOccurrences"] += raw_count
        counts["paletteUtilityOccurrences"] += palette_count
        counts["cssVariableReferences"] += len(VAR_RE.findall(text))
        counts["customPropertyDeclarations"] += len(CUSTOM_PROPERTY_RE.findall(text))
        for name, pattern in MARKERS.items():
            counts[name] += len(pattern.findall(text))

    return {
        "root": str(root),
        "scope": list(DEFAULT_SCAN_ROOTS),
        "sourceFilesScanned": len(files),
        "metrics": {
            **dict(sorted(counts.items())),
            "filesWithRawColors": len(raw_by_file),
            "filesWithPaletteUtilities": len(palette_by_file),
        },
        "topRawColorFiles": [
            {"path": path, "occurrences": count}
            for path, count in raw_by_file.most_common(20)
        ],
        "topPaletteUtilityFiles": [
            {"path": path, "occurrences": count}
            for path, count in palette_by_file.most_common(20)
        ],
        "tokens": token_stats(root),
        "generatedCss": generated_css_stats(root),
    }


def numeric_delta(before: Any, current: Any) -> dict[str, Any]:
    result: dict[str, Any] = {}
    if not isinstance(before, dict) or not isinstance(current, dict):
        return result
    for key in sorted(set(before) | set(current)):
        left = before.get(key)
        right = current.get(key)
        if isinstance(left, (int, float)) and isinstance(right, (int, float)):
            result[key] = right - left
    return result


def render_markdown(payload: dict[str, Any]) -> str:
    current = payload["current"]
    lines = [
        "# Design-system inventory",
        "",
        f"- Current root: {current['root']}",
        f"- Files scanned: {current['sourceFilesScanned']}",
        "",
        "## Current metrics",
        "",
        "| Metric | Value |",
        "|---|---:|",
    ]
    for key, value in current["metrics"].items():
        lines.append(f"| {key} | {value} |")
    if "baseline" in payload:
        lines.extend(
            [
                "",
                "## Delta from baseline",
                "",
                "| Metric | Delta |",
                "|---|---:|",
            ]
        )
        for key, value in payload["delta"]["metrics"].items():
            lines.append(f"| {key} | {value:+} |")
    lines.extend(
        [
            "",
            "Counts are mechanical signals. They do not replace owner and state classification.",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    args = parser.parse_args()

    payload: dict[str, Any] = {"current": analyze(args.root)}
    if args.baseline:
        payload["baseline"] = analyze(args.baseline)
        payload["delta"] = {
            "metrics": numeric_delta(
                payload["baseline"]["metrics"], payload["current"]["metrics"]
            ),
            "tokens": numeric_delta(
                payload["baseline"]["tokens"], payload["current"]["tokens"]
            ),
            "generatedCss": numeric_delta(
                payload["baseline"]["generatedCss"], payload["current"]["generatedCss"]
            ),
        }
    if args.format == "markdown":
        print(render_markdown(payload))
    else:
        json.dump(payload, sys.stdout, indent=2, ensure_ascii=False)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

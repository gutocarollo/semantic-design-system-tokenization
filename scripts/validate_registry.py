#!/usr/bin/env python3
"""Validate semantic contract metadata and ownership in a token registry."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterator


NAME_RE = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)+$")
DEFAULT_FORBIDDEN_SEGMENTS = {
    "content",
    "foreground",
    "label",
    "semantic",
    "surface",
}
ALLOWED_TYPES = {
    "border",
    "color",
    "cubicBezier",
    "dimension",
    "duration",
    "fontFamily",
    "fontWeight",
    "gradient",
    "number",
    "shadow",
    "strokeStyle",
    "transition",
    "typography",
}


def iter_contracts(payload: dict[str, Any]) -> Iterator[tuple[str, str, dict[str, Any]]]:
    contracts = payload.get("contracts")
    if isinstance(contracts, list):
        for index, item in enumerate(contracts):
            if isinstance(item, dict):
                name = str(item.get("name", f"<index:{index}>"))
                yield "public", name, item
        return
    if not isinstance(contracts, dict):
        return
    for layer, entries in contracts.items():
        if isinstance(entries, list):
            for index, item in enumerate(entries):
                if isinstance(item, dict):
                    name = str(item.get("name", f"<index:{index}>"))
                    yield str(layer), name, item
        elif isinstance(entries, dict):
            for name, item in entries.items():
                if isinstance(item, dict):
                    yield str(layer), str(name), item


def owner_names(payload: dict[str, Any]) -> set[str]:
    owners = payload.get("owners", {})
    if isinstance(owners, dict):
        return set(owners)
    if isinstance(owners, list):
        return {
            str(item.get("name"))
            for item in owners
            if isinstance(item, dict) and item.get("name")
        }
    return set()


def validate(payload: dict[str, Any], strict_names: bool) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    owners = owner_names(payload)
    seen: set[str] = set()
    counts = {
        "contracts": 0,
        "owners": len(owners),
        "missingType": 0,
        "missingDescription": 0,
        "missingBindings": 0,
        "missingOwner": 0,
    }

    for layer, name, contract in iter_contracts(payload):
        counts["contracts"] += 1
        prefix = f"{layer}.{name}"
        if name in seen:
            errors.append({"code": "duplicate-name", "contract": prefix})
        seen.add(name)
        if not NAME_RE.fullmatch(name):
            errors.append({"code": "invalid-name", "contract": prefix})

        token_type = contract.get("type")
        if not isinstance(token_type, str) or not token_type:
            counts["missingType"] += 1
            errors.append({"code": "missing-explicit-type", "contract": prefix})
        elif token_type not in ALLOWED_TYPES:
            warnings.append({"code": "unknown-type", "contract": prefix})

        owner = contract.get("owner")
        if not isinstance(owner, str) or not owner:
            counts["missingOwner"] += 1
            errors.append({"code": "missing-owner", "contract": prefix})
        elif owner not in owners:
            errors.append({"code": "undeclared-owner", "contract": prefix})

        description = contract.get("description")
        if not isinstance(description, str) or not description.strip():
            counts["missingDescription"] += 1
            errors.append({"code": "missing-description", "contract": prefix})

        bindings = contract.get("bindings")
        if (
            not isinstance(bindings, list)
            or not bindings
            or not all(isinstance(item, str) and item for item in bindings)
        ):
            counts["missingBindings"] += 1
            errors.append({"code": "missing-bindings", "contract": prefix})

        if "value" not in contract and "$value" not in contract:
            errors.append({"code": "missing-value", "contract": prefix})

        suspicious = sorted(DEFAULT_FORBIDDEN_SEGMENTS & set(name.split("-")))
        if suspicious:
            record = {
                "code": "ambiguous-name-segment",
                "contract": prefix,
                "segments": ",".join(suspicious),
            }
            if strict_names:
                errors.append(record)
            else:
                warnings.append(record)

        if isinstance(owner, str):
            segments = name.split("-")
            if owner not in segments:
                warnings.append({"code": "owner-not-visible-in-name", "contract": prefix})

    if not owners:
        errors.append({"code": "missing-owners-registry", "contract": "<root>"})
    if counts["contracts"] == 0:
        errors.append({"code": "missing-contracts", "contract": "<root>"})

    return {
        "ok": not errors,
        "counts": counts,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    parser.add_argument(
        "--strict-names",
        action="store_true",
        help="Treat ambiguous naming segments as errors instead of warnings.",
    )
    args = parser.parse_args()
    try:
        payload = json.loads(args.registry.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        return 2
    if not isinstance(payload, dict):
        print(json.dumps({"ok": False, "error": "Registry root must be an object."}))
        return 2
    result = validate(payload, args.strict_names)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

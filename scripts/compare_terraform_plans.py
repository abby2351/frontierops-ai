"""Check that a refreshed Terraform plan contains only reviewed pending changes."""

import json
import sys
from pathlib import Path
from typing import Any


def _is_pending(actions: list[str]) -> bool:
    return actions not in (["no-op"], ["read"])


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def unreviewed_changes(
    reviewed: dict[str, Any],
    refreshed: dict[str, Any],
) -> list[str]:
    reviewed_resources = {
        _canonical_json(resource)
        for resource in reviewed.get("resource_changes", [])
        if _is_pending(resource.get("change", {}).get("actions", []))
    }
    differences = []

    for resource in refreshed.get("resource_changes", []):
        actions = resource.get("change", {}).get("actions", [])
        if not _is_pending(actions):
            continue
        if _canonical_json(resource) not in reviewed_resources:
            differences.append(resource.get("address", "<unknown resource>"))

    reviewed_outputs = {
        name: _canonical_json(change)
        for name, change in reviewed.get("output_changes", {}).items()
        if _is_pending(change.get("actions", []))
    }
    for name, change in refreshed.get("output_changes", {}).items():
        if not _is_pending(change.get("actions", [])):
            continue
        if reviewed_outputs.get(name) != _canonical_json(change):
            differences.append(f"output.{name}")

    return differences


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 2:
        print(
            "Usage: compare_terraform_plans.py <reviewed-plan.json> <refreshed-plan.json>",
            file=sys.stderr,
        )
        return 2

    reviewed = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    refreshed = json.loads(Path(args[1]).read_text(encoding="utf-8"))
    differences = unreviewed_changes(reviewed, refreshed)
    if differences:
        print("Refreshed plan contains pending changes not covered by the approved plan:")
        for address in differences:
            print(f"- {address}")
        return 1

    print("All pending refreshed resource and output changes match the approved plan.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

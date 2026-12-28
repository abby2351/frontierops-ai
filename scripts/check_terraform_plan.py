"""Reject Terraform plans that delete or replace managed resources."""

import json
import sys
from typing import Any


def destructive_changes(plan: dict[str, Any]) -> list[tuple[str, list[str]]]:
    changes = []
    for resource in plan.get("resource_changes", []):
        actions = resource.get("change", {}).get("actions", [])
        if "delete" in actions:
            changes.append((resource.get("address", "<unknown>"), actions))
    return changes


def main() -> int:
    plan = json.load(sys.stdin)
    changes = destructive_changes(plan)
    if changes:
        print("Blocking Terraform plan with resource deletions/replacements:")
        for address, actions in changes:
            print(f"- {address}: {', '.join(actions)}")
        return 1

    print("Terraform plan contains no resource deletions or replacements.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

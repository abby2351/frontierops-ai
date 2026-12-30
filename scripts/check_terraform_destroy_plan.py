"""Allow only Terraform destroy plans that delete the expected resource group."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ALLOWED_RESOURCE_ACTIONS = (["delete"], ["no-op"], ["read"])
ALLOWED_OUTPUT_ACTIONS = (["delete"], ["no-op"])


def invalid_destroy_changes(
    plan: dict[str, Any],
    required_delete_address: str | None = None,
) -> list[str]:
    problems = []
    deleted_addresses = set()

    for resource in plan.get("resource_changes", []):
        address = resource.get("address", "<unknown resource>")
        actions = resource.get("change", {}).get("actions", [])
        if actions not in ALLOWED_RESOURCE_ACTIONS:
            problems.append(f"{address}: unexpected actions {actions}")
        if actions == ["delete"]:
            deleted_addresses.add(address)

    for name, change in plan.get("output_changes", {}).items():
        actions = change.get("actions", [])
        if actions not in ALLOWED_OUTPUT_ACTIONS:
            problems.append(f"output.{name}: unexpected actions {actions}")

    if required_delete_address and required_delete_address not in deleted_addresses:
        problems.append(
            f"{required_delete_address}: existing resource group is not planned for deletion"
        )

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan_json", type=Path)
    parser.add_argument("--require-delete-address")
    args = parser.parse_args(argv)

    plan = json.loads(args.plan_json.read_text(encoding="utf-8"))
    problems = invalid_destroy_changes(plan, args.require_delete_address)
    if problems:
        print("Blocking unsafe Terraform destroy plan:")
        for problem in problems:
            print(f"- {problem}")
        return 1

    print("Terraform destroy plan contains only deletes, no-ops, and reads.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

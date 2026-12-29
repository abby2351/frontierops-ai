from scripts.check_terraform_plan import destructive_changes
from scripts.compare_terraform_plans import unreviewed_changes


def test_plan_guard_accepts_in_place_and_no_op_changes():
    plan = {
        "resource_changes": [
            {"address": "azurerm_storage_account.this", "change": {"actions": ["update"]}},
            {"address": "azurerm_key_vault.this", "change": {"actions": ["no-op"]}},
        ]
    }

    assert destructive_changes(plan) == []


def test_plan_guard_rejects_resource_deletions_and_replacements():
    plan = {
        "resource_changes": [
            {"address": "azurerm_storage_account.old", "change": {"actions": ["delete"]}},
            {
                "address": "azurerm_linux_web_app.this",
                "change": {"actions": ["delete", "create"]},
            },
        ]
    }

    assert destructive_changes(plan) == [
        ("azurerm_storage_account.old", ["delete"]),
        ("azurerm_linux_web_app.this", ["delete", "create"]),
    ]


def _resource(address, actions, before, after):
    return {
        "address": address,
        "mode": "managed",
        "type": "azurerm_storage_account",
        "name": "this",
        "provider_name": "registry.terraform.io/hashicorp/azurerm",
        "change": {
            "actions": actions,
            "before": before,
            "after": after,
            "after_unknown": {},
            "before_sensitive": {},
            "after_sensitive": {},
            "replace_paths": [],
        },
    }


def test_refreshed_plan_can_drop_changes_already_completed():
    reviewed = {
        "resource_changes": [
            _resource(
                "azurerm_storage_account.this",
                ["update"],
                {"tags": {}},
                {"tags": {"env": "prod"}},
            ),
            _resource(
                "azurerm_role_assignment.reader",
                ["create"],
                None,
                {"principal_id": "identity"},
            ),
        ],
        "output_changes": {},
    }
    refreshed = {
        "resource_changes": [
            _resource(
                "azurerm_storage_account.this",
                ["update"],
                {"tags": {}},
                {"tags": {"env": "prod"}},
            ),
            _resource(
                "azurerm_role_assignment.reader",
                ["no-op"],
                {"principal_id": "identity"},
                {"principal_id": "identity"},
            ),
        ],
        "output_changes": {},
    }

    assert unreviewed_changes(reviewed, refreshed) == []


def test_refreshed_plan_rejects_new_pending_resource_changes():
    reviewed = {"resource_changes": [], "output_changes": {}}
    refreshed = {
        "resource_changes": [
            _resource(
                "azurerm_storage_account.this",
                ["update"],
                {"tags": {}},
                {"tags": {"env": "prod"}},
            ),
        ],
        "output_changes": {},
    }

    assert unreviewed_changes(reviewed, refreshed) == ["azurerm_storage_account.this"]


def test_refreshed_plan_rejects_modified_target_for_reviewed_change():
    reviewed = {
        "resource_changes": [
            _resource(
                "azurerm_storage_account.this",
                ["update"],
                {"tags": {}},
                {"tags": {"env": "prod"}},
            ),
        ],
        "output_changes": {},
    }
    refreshed = {
        "resource_changes": [
            _resource(
                "azurerm_storage_account.this",
                ["update"],
                {"tags": {}},
                {"tags": {"env": "other"}},
            ),
        ],
        "output_changes": {},
    }

    assert unreviewed_changes(reviewed, refreshed) == ["azurerm_storage_account.this"]


def test_refreshed_plan_rejects_changed_action_for_same_resource():
    reviewed = {
        "resource_changes": [
            _resource(
                "azurerm_storage_account.this",
                ["update"],
                {"tags": {}},
                {"tags": {"env": "prod"}},
            ),
        ],
        "output_changes": {},
    }
    refreshed = {
        "resource_changes": [
            _resource(
                "azurerm_storage_account.this",
                ["delete", "create"],
                {"tags": {}},
                {"tags": {"env": "prod"}},
            ),
        ],
        "output_changes": {},
    }

    assert unreviewed_changes(reviewed, refreshed) == ["azurerm_storage_account.this"]


def test_refreshed_plan_allows_outputs_that_are_already_no_op():
    reviewed = {
        "resource_changes": [],
        "output_changes": {
            "app_id": {
                "actions": ["update"],
                "before": "old",
                "after": "new",
                "after_sensitive": False,
            }
        },
    }
    refreshed = {
        "resource_changes": [],
        "output_changes": {
            "app_id": {
                "actions": ["no-op"],
                "before": "new",
                "after": "new",
                "after_sensitive": False,
            }
        },
    }

    assert unreviewed_changes(reviewed, refreshed) == []

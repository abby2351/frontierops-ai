from scripts.check_terraform_plan import destructive_changes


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

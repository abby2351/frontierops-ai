from scripts.check_terraform_destroy_plan import invalid_destroy_changes


def test_destroy_plan_accepts_deletes_and_no_ops():
    plan = {
        "resource_changes": [
            {"address": "azurerm_storage_account.this", "change": {"actions": ["delete"]}},
            {"address": "azurerm_resource_group.this", "change": {"actions": ["no-op"]}},
        ],
        "output_changes": {
            "app_id": {"actions": ["delete"]},
            "region": {"actions": ["no-op"]},
        },
    }

    assert invalid_destroy_changes(plan) == []


def test_destroy_plan_rejects_creates_updates_and_replacements():
    plan = {
        "resource_changes": [
            {"address": "azurerm_linux_web_app.new", "change": {"actions": ["create"]}},
            {"address": "azurerm_storage_account.this", "change": {"actions": ["update"]}},
            {
                "address": "azurerm_key_vault.this",
                "change": {"actions": ["delete", "create"]},
            },
        ],
        "output_changes": {},
    }

    assert invalid_destroy_changes(plan) == [
        "azurerm_linux_web_app.new: unexpected actions ['create']",
        "azurerm_storage_account.this: unexpected actions ['update']",
        "azurerm_key_vault.this: unexpected actions ['delete', 'create']",
    ]


def test_destroy_plan_requires_existing_resource_group_deletion():
    plan = {
        "resource_changes": [
            {"address": "azurerm_storage_account.this", "change": {"actions": ["delete"]}},
        ],
        "output_changes": {},
    }

    assert invalid_destroy_changes(
        plan,
        "module.rg.azurerm_resource_group.this",
    ) == [
        "module.rg.azurerm_resource_group.this: existing resource group is not planned for deletion"
    ]


def test_destroy_plan_rejects_existing_resource_group_not_deleted():
    plan = {
        "resource_changes": [
            {
                "address": "module.rg.azurerm_resource_group.this",
                "change": {"actions": ["no-op"]},
            },
        ],
        "output_changes": {},
    }

    assert invalid_destroy_changes(
        plan,
        "module.rg.azurerm_resource_group.this",
    ) == [
        "module.rg.azurerm_resource_group.this: existing resource group is not planned for deletion"
    ]


def test_empty_state_destroy_plan_is_valid():
    assert invalid_destroy_changes({"resource_changes": [], "output_changes": {}}) == []

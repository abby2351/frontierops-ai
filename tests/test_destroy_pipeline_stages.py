from pathlib import Path


def test_production_destroy_depends_on_dev_only_for_both_request():
    pipeline = (
        Path(__file__).parents[1] / "pipelines" / "azure-pipelines-destroy.yml"
    ).read_text(encoding="utf-8")

    assert (
        "    dependsOn:\n"
        "      - PlanProdDestroy\n"
        "      - ${{ if eq(parameters.targetEnvironment, 'both') }}:\n"
        "          - DestroyDev\n"
        "    condition: and(succeeded(), "
        "in('${{ parameters.targetEnvironment }}', 'prod', 'both'))\n"
    ) in pipeline


def test_destroy_apply_persists_refreshed_state_when_no_deletions_remain():
    template = (
        Path(__file__).parents[1]
        / "pipelines"
        / "templates"
        / "terraform-destroy-apply.yml"
    ).read_text(encoding="utf-8")

    no_changes_message = (
        'echo "No resource deletions remain; applying the refreshed plan '
        'to reconcile Terraform state."'
    )
    zero_change_start = template.index(
        '        if [[ "$change_count" -eq 0 ]]; then'
    )
    zero_change_end = template.index("\n        fi", zero_change_start)
    apply_command = 'terraform -chdir="$TF_ROOT" apply \\'

    assert no_changes_message in template
    assert "exit 0" not in template[zero_change_start:zero_change_end]
    assert template.index(no_changes_message) < template.index(apply_command)

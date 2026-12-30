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

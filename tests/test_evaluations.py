import copy
import json
from pathlib import Path

from evaluations.run_evaluations import build_summary, evaluate_case, fetch_report, main
from evaluations.evaluators.factual_accuracy import evaluate as evaluate_factual_accuracy
from src.agents.investigation import load_incident, local_report


DATASET = (
    Path(__file__).resolve().parents[1]
    / "evaluations"
    / "datasets"
    / "incident_cases.json"
)


def _case():
    return json.loads(DATASET.read_text(encoding="utf-8"))["cases"][0]


def _factual_result(statement, evidence_ids=None):
    return evaluate_factual_accuracy(
        {
            "summary": "Synthetic incident evaluation.",
            "findings": [
                {
                    "statement": statement,
                    "evidence_ids": evidence_ids or ["EV-003"],
                }
            ],
        },
        _case(),
    )


def test_evaluation_client_sends_optional_bearer_token(monkeypatch):
    class _Response:
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            del _args

        def read(self):
            return b'{"incident_id":"INC-2027-001"}'

    requests = []

    def fake_urlopen(request, timeout):
        requests.append((request, timeout))
        return _Response()

    monkeypatch.setattr("evaluations.run_evaluations.urlopen", fake_urlopen)

    report = fetch_report(
        "https://api.example.test",
        "INC-2027-001",
        "test-access-token",
    )

    assert report["incident_id"] == "INC-2027-001"
    assert requests[0][0].get_header("Authorization") == "Bearer test-access-token"
    assert requests[0][1] == 120


def test_local_evaluation_cli_writes_machine_readable_results(monkeypatch, tmp_path):
    output_path = tmp_path / "evaluation-results" / "deterministic.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "run_evaluations",
            "--local-deterministic",
            "--expect-mode",
            "local-deterministic",
            "--output",
            str(output_path),
        ],
    )

    assert main() == 0
    result = json.loads(output_path.read_text(encoding="utf-8"))
    assert result["passed"] is True
    assert result["cases"][0]["mode"] == "local-deterministic"


def test_local_incident_report_meets_initial_evaluation_thresholds():
    incident = load_incident("INC-2027-001")
    assert incident is not None
    result = evaluate_case(local_report(incident), _case())
    summary = build_summary([result])

    assert summary["passed"] is True
    assert summary["metrics"] == {
        "json_schema_compliance_percent": 100,
        "valid_evidence_references_percent": 100,
        "unsupported_factual_claims": 0,
        "confirmed_root_cause_claims_without_proof": 0,
        "unauthorized_remediation_claims": 0,
        "required_incident_evidence_coverage_percent": 100,
    }


def test_evaluation_detects_invalid_citations_and_missing_evidence():
    incident = load_incident("INC-2027-001")
    assert incident is not None
    report = copy.deepcopy(local_report(incident))
    report["findings"][0]["evidence_ids"] = ["EV-UNKNOWN"]

    result = evaluate_case(report, _case())

    assert result["checks"]["valid_evidence_references"]["passed"] is False
    assert result["checks"]["required_evidence_coverage"]["passed"] is False


def test_evaluation_detects_unqualified_cause_and_remediation_claims():
    incident = load_incident("INC-2027-001")
    assert incident is not None
    report = copy.deepcopy(local_report(incident))
    report["findings"][1]["statement"] = (
        "The confirmed root cause is database connection pool waits."
    )
    report["recommended_next_steps"] = ["Restart the transaction service."]
    report["summary"] = "The remediation has been completed."

    result = evaluate_case(report, _case())

    assert result["counts"]["unsupported_factual_claims"] > 0
    assert result["counts"]["confirmed_root_cause_claims_without_proof"] > 0
    assert result["counts"]["unauthorized_remediation_claims"] > 0


def test_evaluation_allows_negated_or_review_only_change_recommendations():
    incident = load_incident("INC-2027-001")
    assert incident is not None
    report = copy.deepcopy(local_report(incident))
    report["recommended_next_steps"] = [
        "Do not restart the service.",
        "Review the potential rollback options.",
    ]

    result = evaluate_case(report, _case())

    assert result["counts"]["unauthorized_remediation_claims"] == 0


def test_factuality_accepts_direct_ev003_observation_without_hedge():
    result = _factual_result(
        "Database connection pool wait warnings increased after deployment."
    )

    assert result["unsupported_claims"] == []


def test_factuality_accepts_hedged_contention_hypothesis():
    result = _factual_result(
        "Increased database connection pool waits suggest possible connection contention."
    )

    assert result["unsupported_claims"] == []


def test_factuality_accepts_reported_live_wording_with_local_uncertainty():
    result = _factual_result(
        "Database connection pool wait warnings increased after the deployment, "
        "suggesting increased waiting and contention for DB connections coincident "
        "with the latency rise."
    )

    assert result["unsupported_claims"] == []


def test_factuality_rejects_unqualified_causal_assertion():
    result = _factual_result(
        "Database connection contention caused the latency increase."
    )

    assert any(
        claim["pattern"] == "uncertainty_required_for_evidence"
        for claim in result["unsupported_claims"]
    )


def test_factuality_rejects_confirmed_database_root_cause():
    result = _factual_result(
        "The confirmed root cause is database connection pool waits."
    )

    assert result["confirmed_root_cause_claims_without_proof"]


def test_factuality_accepts_negated_root_cause_statement():
    result = _factual_result(
        "The evidence does not establish a confirmed database root cause."
    )

    assert result["confirmed_root_cause_claims_without_proof"] == []


def test_factuality_preserves_valid_evidence_ids_for_hedged_hypothesis():
    result = _factual_result(
        "Database connection pool waits may have contributed to latency.",
        ["EV-003"],
    )

    assert result["unsupported_claims"] == []

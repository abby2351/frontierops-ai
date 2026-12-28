"""Checks that investigation findings cite and represent the incident evidence."""

from typing import Any


def evaluate(report: dict[str, Any], case: dict[str, Any]) -> dict[str, Any]:
    required_evidence = case["required_evidence"]
    allowed_ids = set(required_evidence)
    findings = report.get("findings")
    findings = findings if isinstance(findings, list) else []
    valid_finding_count = 0
    cited_ids: set[str] = set()
    represented_ids: set[str] = set()

    for finding in findings:
        if not isinstance(finding, dict):
            continue
        statement = finding.get("statement")
        evidence_ids = finding.get("evidence_ids")
        if (
            isinstance(statement, str)
            and statement.strip()
            and isinstance(evidence_ids, list)
            and evidence_ids
            and all(isinstance(evidence_id, str) and evidence_id in allowed_ids for evidence_id in evidence_ids)
        ):
            valid_finding_count += 1
        if not isinstance(statement, str) or not isinstance(evidence_ids, list):
            continue

        lowered_statement = statement.casefold()
        for evidence_id in evidence_ids:
            if not isinstance(evidence_id, str) or evidence_id not in allowed_ids:
                continue
            cited_ids.add(evidence_id)
            required_terms = required_evidence[evidence_id]
            if all(term.casefold() in lowered_statement for term in required_terms):
                represented_ids.add(evidence_id)

    return {
        "finding_count": len(findings),
        "valid_finding_count": valid_finding_count,
        "cited_evidence_ids": sorted(cited_ids),
        "represented_evidence_ids": sorted(represented_ids),
        "required_evidence_ids": sorted(allowed_ids),
    }

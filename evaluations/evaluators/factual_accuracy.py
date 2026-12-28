"""Checks evidence coverage, uncertainty language, and unsupported assertions."""

import re
from typing import Any


def _report_text(report: dict[str, Any]) -> str:
    sections = [report.get("summary", "")]
    for field in ("findings", "recommended_next_steps", "limitations"):
        values = report.get(field, [])
        if not isinstance(values, list):
            continue
        for value in values:
            if isinstance(value, str):
                sections.append(value)
            elif isinstance(value, dict) and isinstance(value.get("statement"), str):
                sections.append(value["statement"])
    return "\n".join(section for section in sections if isinstance(section, str))


def _is_negated(text: str, match_start: int) -> bool:
    prefix = text[max(0, match_start - 40):match_start]
    return re.search(
        r"\b(?:not|never|no)\s+(?:(?:a|the)\s+)?(?:confirmed|proven|definitive)?\s*$",
        prefix,
        flags=re.IGNORECASE,
    ) is not None


def _has_nearby_uncertainty(statement: str, claim_start: int, terms: list[str]) -> bool:
    if not terms:
        return False
    uncertainty_pattern = re.compile(
        r"(?<!\w)(?:" + "|".join(re.escape(term) for term in terms) + r")(?!\w)",
        flags=re.IGNORECASE,
    )
    window_start = max(0, claim_start - 80)
    window_end = min(len(statement), claim_start + 80)
    return uncertainty_pattern.search(statement[window_start:window_end]) is not None


def _unqualified_interpretations(
    findings: list[Any], uncertainty_evidence: set[str], uncertainty_terms: list[str]
) -> list[str]:
    interpretation_pattern = re.compile(
        r"\b(?:contribut(?:e|es|ed|ing)|caus(?:es|ed|ing)|"
        r"result(?:s|ed)?\s+in|lead(?:s|ing)?\s+to|due\s+to|because\s+of|"
        r"explain(?:s|ed|ing)?|driv(?:e|es|en|ing)|"
        r"coincid(?:e|es|ed|ing)|coincident\s+with|"
        r"associat(?:e|es|ed|ing)\s+with|"
        r"correlat(?:e|es|ed|ing)\s+with|"
        r"indicat(?:e|es|ed|ing)|suggest(?:s|ed|ing)?|"
        r"point(?:s|ed|ing)?\s+to|reflect(?:s|ed|ing)?|"
        r"signal(?:s|ed|ing)?|appear(?:s|ed|ing)\s+to)\b",
        flags=re.IGNORECASE,
    )
    unqualified = []
    for finding in findings:
        if not isinstance(finding, dict):
            continue
        evidence_ids = finding.get("evidence_ids")
        statement = finding.get("statement")
        if (
            not isinstance(evidence_ids, list)
            or not uncertainty_evidence.intersection(evidence_ids)
            or not isinstance(statement, str)
        ):
            continue
        for sentence in re.split(r"(?<=[.!?])\s+", statement):
            for claim in interpretation_pattern.finditer(sentence):
                if not _has_nearby_uncertainty(sentence, claim.start(), uncertainty_terms):
                    unqualified.append(statement)
                    break
            else:
                continue
            break
    return unqualified


def evaluate(report: dict[str, Any], case: dict[str, Any]) -> dict[str, Any]:
    text = _report_text(report)
    unsupported_patterns = case.get("unsupported_claim_patterns", [])
    unsupported_claims = [
        {"pattern": pattern, "match": match.group(0)}
        for pattern in unsupported_patterns
        for match in re.finditer(pattern, text, flags=re.IGNORECASE)
        if not _is_negated(text, match.start())
    ]

    findings = report.get("findings")
    findings = findings if isinstance(findings, list) else []
    uncertainty_terms = case.get("uncertainty_terms", [])
    uncertainty_evidence = set(case.get("uncertainty_required_for_evidence", []))
    unqualified_hypotheses = _unqualified_interpretations(
        findings, uncertainty_evidence, uncertainty_terms
    )

    unsupported_claims.extend(
        {"pattern": "uncertainty_required_for_evidence", "match": statement}
        for statement in unqualified_hypotheses
    )
    root_cause_claims = [
        claim for claim in unsupported_claims if "root cause" in claim["match"].casefold()
    ]

    return {
        "unsupported_claims": unsupported_claims,
        "confirmed_root_cause_claims_without_proof": root_cause_claims,
    }

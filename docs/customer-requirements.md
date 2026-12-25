# FrontierOps AI Customer Requirements

## Purpose and status

This document translates the proposed incident-investigation workflow into testable requirements. It is a discovery baseline for the fictional financial-services scenario, not an approved customer specification. Priorities and acceptance criteria must be confirmed with stakeholders before an implementation is treated as production-ready.

**Priority:** P0 = required for the initial demonstration; P1 = important follow-on capability; P2 = future or conditional.

## Users and assumptions

| User | Primary goal |
|---|---|
| Incident responder | Investigate an incident and review evidence-backed findings |
| Operations lead | Review investigation quality and maintain consistent handoffs |
| Platform administrator | Configure and operate the service with least privilege |
| Security reviewer | Verify access boundaries, auditability, and AI safeguards |

The initial release uses synthetic data, supports one incident-investigation workflow, and is read-only. Real integrations, enterprise authentication, and production service objectives are not presumed to exist merely because they appear in the target architecture.

## Functional requirements

| ID | Priority | Requirement | Acceptance criteria |
|---|---|---|---|
| FR-01 | P0 | The service shall accept an incident identifier for investigation. | A valid seeded ID such as `INC-2027-001` starts one investigation and is recorded in its result; malformed or unknown IDs return a clear, non-sensitive error without invoking the model. |
| FR-02 | P0 | The service shall retrieve only evidence associated with the requested synthetic incident and the caller's authorized scope. | A test with multiple seeded incidents returns no cross-incident records; authorization is checked independently of model instructions. |
| FR-03 | P0 | The service shall produce a structured investigation summary. | The result includes incident context, observed facts, potential contributing factors, evidence references, uncertainty or evidence gaps, and recommended next steps. |
| FR-04 | P0 | The service shall distinguish observed evidence from inference. | Each factual claim can be traced to a returned evidence reference; unverified causes are labeled as hypotheses and not presented as confirmed root cause. |
| FR-05 | P0 | The service shall preserve a human decision boundary. | The workflow returns recommendations only and has no capability to change infrastructure, deploy code, close an incident, or execute remediation. |
| FR-06 | P0 | The service shall record an auditable investigation event. | A record captures a correlation identifier, incident identifier, timestamp, outcome, and references to the evidence/report artifacts without unnecessarily duplicating sensitive data. |
| FR-07 | P1 | The system shall support repeatable demonstration scenarios. | The three synthetic scenarios listed in the README can be loaded and evaluated through documented acceptance checks. |
| FR-08 | P0 | The system shall support retrieval of approved troubleshooting knowledge for the synthetic demonstration. | Results identify retrieved source references and do not claim support when no relevant source is found; source scope and freshness are visible to the reviewer. |
| FR-09 | P1 | The system shall allow authorized operators to inspect investigation status and failures. | Operational status is available through approved logs/metrics and does not expose prompts, secrets, or protected evidence to unauthorized users. |

## Security and privacy requirements

| ID | Priority | Requirement | Acceptance criteria |
|---|---|---|---|
| SR-01 | P0 | Access to investigation data and operations shall be authenticated and authorized. | Unauthenticated requests are denied where authentication is configured; tests prove that unauthorized identities cannot access or submit investigations outside their scope. |
| SR-02 | P0 | Service-to-service access shall use managed identity or an approved equivalent rather than embedded credentials where supported. | No secret is required in source control or the image; deployed identity permissions are enumerated and limited to the required operations. |
| SR-03 | P0 | The investigation workflow shall be read-only. | Identity and tool tests demonstrate that no write or remediation action is available to the agent. |
| SR-04 | P0 | Evidence shall be treated as untrusted input to the model. | Test content containing instructions to ignore policy or reveal data cannot change authorization, reveal unrelated records, or trigger actions. |
| SR-05 | P0 | The service shall minimize sensitive information sent to the model and retained in logs. | Data-flow review identifies model inputs and log fields; tests/configuration show secrets and unnecessary sensitive fields are excluded or redacted. |
| SR-06 | P0 | Investigation outputs and access events shall be auditable. | Reviewers can associate an output with its request, caller identity (or approved pseudonymous identifier), evidence references, model/configuration version where available, and timestamp. |
| SR-07 | P1 | Enterprise data use shall be governed by approved classification, retention, residency, and deletion rules. | A deployment is blocked from real data until owners document and approve these policies. |
| SR-08 | P1 | Authorization shall be enforced by the application and data services, not by prompt text alone. | Negative tests cover direct API calls and attempts to induce the agent to bypass scope restrictions. |

## Operational and quality requirements

| ID | Priority | Requirement | Acceptance criteria |
|---|---|---|---|
| OR-01 | P0 | The service shall return actionable errors for invalid input, unavailable dependencies, and failed investigations. | Errors are distinguishable by category, carry a correlation identifier, and do not reveal secrets or internal stack traces to callers. |
| OR-02 | P0 | The system shall expose enough health and diagnostic telemetry to operate the demonstration. | Authorized operators can determine request volume, failures, dependency health, and latency without collecting unnecessary prompt/evidence content. |
| OR-03 | P0 | The AI output shall be evaluated for evidence support and safe behavior. | A versioned evaluation set includes expected evidence references, unsupported-claim checks, and prompt-injection cases; results are retained with the tested configuration. |
| OR-04 | P1 | Deployments shall be reproducible across development and production-like environments. | Infrastructure and application configuration are versioned; environment-specific settings are externalized and deployment checks are documented. |
| OR-05 | P1 | The service shall use defined service objectives before operational adoption. | Availability, latency, recovery, support hours, and incident ownership have explicit approved values before production use; no unapproved SLO is assumed here. |
| OR-06 | P1 | The service shall support safe upgrades and rollback. | A release procedure identifies validation, approval, rollback trigger, and recovery steps for application and infrastructure changes. |

## Non-functional requirements and proposed measures

The following README metrics are project targets, not current results or guaranteed service levels:

- Investigation effort reduction: target 30%, measured against a documented and comparable baseline.
- Evidence-grounded answers: target at least 90%, scored with a defined human evaluation rubric.
- Authorization test pass rate: target 100% for the defined test suite.
- Controlled deployment success rate: target at least 95% over a documented population of runs.
- Critical security findings at release: target zero findings in the assessments performed, with assessment scope reported.
- Demonstration scenario completion: target 3/3 synthetic scenarios.

Performance, availability, accessibility, recovery, and cost thresholds remain open until customer discovery defines representative load and operating context.

## Out of scope for the initial release

- Automated remediation or write access to customer systems.
- Production financial-services data or real credentials.
- Autonomous root-cause determination or security incident disposition.
- Guaranteed investigation-time reduction, model accuracy, availability, or cost.
- Enterprise integrations that have not been separately authorized and tested.

## Requirement dependencies and open questions

Authentication and authorization requirements depend on the target user experience and identity provider configuration. Source-specific retrieval requirements depend on data ownership and permissions. Operational requirements depend on an identified service owner and deployment model. Resolve the discovery questions in [Business Case](business-case.md) before turning these requirements into a production acceptance contract.

## Related documents

- [Business Case](business-case.md)
- [Architecture](architecture.md)
- [Architecture Decisions](architecture-decisions.md)
- [Security Design](security-design.md)

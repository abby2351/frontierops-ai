# FrontierOps AI Architecture

## Purpose and status

This document describes a proposed architecture for the FrontierOps AI portfolio demonstration. It is aligned with the README and customer-requirements baseline. It is not a deployment specification, a production readiness claim, or approval to connect to real customer systems. Azure service availability, regional support, product capabilities, and pricing must be verified for the selected deployment when implementation begins.

## Architecture goals

- Demonstrate a complete, read-only incident investigation using synthetic data.
- Keep authorization and evidence selection outside of model-generated instructions.
- Make outputs traceable to supporting evidence and show uncertainty.
- Separate the API, orchestration, integrations, and security responsibilities.
- Provide a path from local development to controlled demonstration without implying that real-data integrations are already approved.

## Context and logical components

```mermaid
flowchart LR
    U[Authorized responder] -->|incident ID| API[FastAPI application]
    API --> AUTH[Identity and authorization checks]
    AUTH --> ORCH[Investigation orchestration]
    ORCH --> DATA[(Synthetic incident and evidence store)]
    ORCH --> FOUNDRY[Microsoft Foundry model endpoint]
    ORCH --> AUDIT[Audit and operational telemetry]
    ORCH -->|structured report with evidence references| API
    API --> U
    ADMIN[Platform operator] -->|approved deployment and configuration| API
```

In the portfolio MVP, the incident/evidence store is a bounded synthetic dataset. The README lists Azure Blob Storage as the proposed storage technology and Azure AI Search as a planned capability; neither implies that a production data store or index is already deployed. Microsoft Foundry is the proposed model service. The exact model, API surface, deployment topology, and data-processing settings remain deployment decisions.

## Components and responsibilities

| Component | Responsibility | Boundary |
|---|---|---|
| User interface / API client | Submit an incident identifier and present the structured report | Treats report text as untrusted; performs no privileged actions |
| FastAPI API | Validate request shape, create correlation ID, invoke authorized workflow, return bounded errors | Does not let client-supplied identity or model output define access |
| Identity and authorization layer | Authenticate caller and authorize incident scope and permitted operations | Enforced before evidence retrieval and independently of prompts |
| Investigation orchestrator | Coordinate data retrieval, context construction, model request, output checks, and audit event | Exposes only narrowly scoped read operations to the workflow |
| Synthetic evidence provider | Return the incident record and associated synthetic telemetry/change evidence | Enforces incident scoping; later source connectors require separate authorization |
| Microsoft Foundry | Generate a candidate investigation summary from minimized context | Not an authorization authority or source of truth |
| Output validation | Check required structure, evidence references, and safety constraints | Invalid or unsupported output is surfaced as a failure or clearly marked incomplete |
| Audit / telemetry | Record security-relevant access and operational events | Minimize sensitive payloads; access is restricted and retention is policy-driven |
| Infrastructure and deployment | Provision and configure approved Azure resources and application hosting | Environment-specific settings and permissions are managed outside application source |

## MVP request and data flow

1. A responder submits an incident ID to the API.
2. The API validates the input, establishes a correlation ID, and authenticates/authorizes the caller according to the deployed configuration.
3. The orchestrator requests only the records associated with that incident from the synthetic evidence provider.
4. The provider returns a bounded set of relevant evidence with stable identifiers and source metadata. It must not return unrelated incidents.
5. The orchestrator minimizes and labels the context, distinguishing facts, timestamps, sources, and untrusted evidence text.
6. The orchestrator sends only the necessary context to the configured Microsoft Foundry endpoint using the service identity and approved configuration.
7. The candidate output is checked for required sections, evidence references, and obvious policy violations. It is not treated as verified truth.
8. The service records an audit event and returns the report, including evidence references, hypotheses, uncertainty, and human next steps.
9. A human responder reviews the evidence and decides what action, if any, to take. The MVP has no remediation capability.

When authentication is not yet configured in local development, tests must use an explicit test identity or a documented local-only mode; that mode must not be enabled for a deployed environment.

## Evidence and output contract

The investigation result should include:

- Incident identifier and investigation correlation identifier.
- Concise summary of the observed condition and time window, when available.
- Observed facts with stable references to the supporting evidence.
- Potential contributing factors labeled as hypotheses, with supporting and conflicting evidence where available.
- Missing, stale, or contradictory evidence and relevant uncertainty.
- Recommended next investigative steps for a human responder.
- Model/configuration metadata and timestamp where available and appropriate for audit.

The model must not fabricate a source reference. The application should reject, flag, or clearly mark claims whose evidence references do not resolve to the retrieved evidence set. A valid citation is not, by itself, proof that an interpretation is correct.

## Integration roadmap and boundaries

| Capability | Initial demonstration | Later capability / condition |
|---|---|---|
| Incident and telemetry evidence | Synthetic fixtures | Approved, read-only connectors with source-specific identity, scope, limits, and audit |
| Microsoft Foundry | Proposed model inference | Confirm model, region, safety settings, quota, data handling, and evaluation before use |
| Azure Blob Storage | Candidate storage for synthetic files/artifacts | Select based on retention, access, encryption, and operational needs |
| Azure AI Search | Not required for the first investigation; the demo may use bounded synthetic knowledge fixtures | Add for approved enterprise knowledge retrieval after indexing, ACL propagation, freshness, and citation behavior are designed |
| Azure Monitor / Log Analytics | Operational telemetry and possible future evidence source | Separate platform observability from customer incident data; define query limits and access scopes |
| Microsoft Sentinel | Not required for the application-performance MVP | Add only for an authorized security investigation use case and governed connector |
| Azure Resource Graph | Not required for the first scenario | Read-only diagnostic context after scope and permissions are approved |
| Entra ID | Target enterprise identity integration | Configure application registration, token validation, role/group mapping, and lifecycle ownership |
| Application hosting | Azure hosting is proposed | Select service and network topology after availability, scaling, and operational requirements are known |

## Environment model

The roadmap calls for development and production-like environments. Use separate resource scopes and configuration for each. Development is for engineering and experimentation with synthetic data. Production-like is for controlled demonstrations and deployment validation; it is not production and must not contain real customer data without a separate approval. Use separate identities and least-privilege role assignments per environment, and prevent test-only authentication/configuration from reaching production-like deployments.

Terraform modules may provision resource groups, storage, Log Analytics, Application Insights, Key Vault, AI Search, Microsoft Foundry-related resources, managed identities/RBAC, and hosting. Resource support and module boundaries must be validated against current Azure provider and service capabilities before implementation.

## Failure handling and observability

- Invalid or unknown incidents fail before model invocation with a clear client-safe error.
- Evidence-provider failures are reported as incomplete investigation failures, not replaced with invented evidence.
- Model timeouts, quota errors, or malformed output are surfaced with a correlation ID and appropriate operational event.
- Logs and metrics record request outcome, dependency health, latency, and safe identifiers; prompts, raw evidence, access tokens, and secrets are excluded unless an explicitly approved diagnostic process requires controlled capture.
- Alerting thresholds, availability objectives, recovery objectives, and support ownership are open requirements rather than assumed values.

## Quality attributes and constraints

Security, evidence traceability, and explicit human oversight take precedence over autonomous behavior. The design should support deterministic tests for input validation, evidence scoping, authorization, output shape, and prompt injection. Model output remains probabilistic; evaluations measure behavior on a versioned test set and do not prove correctness on all incidents.

## Related documents

- [Business Case](business-case.md)
- [Customer Requirements](customer-requirements.md)
- [Architecture Decisions](architecture-decisions.md)
- [Security Design](security-design.md)

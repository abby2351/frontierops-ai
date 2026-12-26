# FrontierOps AI Architecture Decisions

## Purpose and status

This register records current design choices for the proposed portfolio MVP. Decisions are provisional until validated during implementation and customer discovery. “Accepted” means selected for the design baseline, not deployed or approved for production.

## ADR-001: Use Azure and Microsoft Foundry as the target platform

**Status:** Accepted for portfolio direction

**Context:** The project is intended to demonstrate enterprise AI operations using Azure and Microsoft services, consistent with the README.

**Decision:** Design the target solution around Azure services and Microsoft Foundry for model inference. Confirm exact service names, regional availability, API versions, model availability, data handling, quotas, and cost when choosing a deployment.

**Consequences:** The design can demonstrate Azure identity, monitoring, infrastructure, and AI integration patterns. It is subject to Azure service availability and pricing and should avoid presenting a conceptual resource list as a deployed architecture.

**Alternatives considered:** A cloud-neutral design or another model platform could reduce platform coupling, but would diverge from the portfolio objective.

## ADR-002: Use Python and FastAPI for the application API

**Status:** Accepted for portfolio direction

**Context:** The README identifies Python and FastAPI for the backend and describes an API-driven investigation workflow.

**Decision:** Use Python/FastAPI as the proposed API layer, with request validation, identity/authorization enforcement, orchestration, and client-safe error handling in the application boundary.

**Consequences:** The design aligns with the chosen stack and supports automated API tests. Runtime, dependency, packaging, and hosting details remain implementation decisions.

**Alternatives considered:** Other API frameworks are viable but are not selected for this portfolio.

## ADR-003: Start with synthetic incident data

**Status:** Accepted

**Context:** A public portfolio demonstration must not rely on customer data or imply access to a real financial-services environment.

**Decision:** Seed the initial workflow with synthetic incident and operational evidence, beginning with `INC-2027-001`.

**Consequences:** The project can demonstrate end-to-end behavior without customer access. Synthetic results cannot establish production performance, customer value, or operational accuracy.

**Alternatives considered:** Connecting to live monitoring systems is out of scope until authorization, data classification, privacy, retention, identity, and operational ownership are approved.

## ADR-004: Make the initial investigation read-only

**Status:** Accepted

**Context:** An AI-generated hypothesis may be incomplete or wrong, and the portfolio MVP has no established customer control plane.

**Decision:** Provide evidence retrieval, summarization, and recommended human next steps only. Do not expose write operations, remediation tools, infrastructure mutations, or incident closure actions to the agent.

**Consequences:** A human retains operational authority. This limits automation benefits but reduces the blast radius of model error and prompt injection.

**Alternatives considered:** Automated or one-click remediation is deferred until a separately reviewed authorization, approval, rollback, and safety design exists.

## ADR-005: Separate authorization from AI instructions

**Status:** Accepted

**Context:** Prompt instructions cannot reliably enforce access control, and retrieved evidence may contain malicious or irrelevant text.

**Decision:** Authenticate and authorize requests in the application and data-access layers before evidence is retrieved. Give the model only a bounded, already-authorized context and no authority to expand its scope.

**Consequences:** Authorization must be tested at each API/data boundary. Prompt wording may reinforce safe behavior but is not a security control.

**Alternatives considered:** Relying on model instructions or user-supplied identity claims is rejected.

## ADR-006: Return evidence references and explicit uncertainty

**Status:** Accepted

**Context:** A fluent summary without inspectable evidence can be misleading during incident response.

**Decision:** Require structured output that separates observed facts from hypotheses, resolves evidence references against the retrieved set, and exposes gaps and uncertainty.

**Consequences:** Output validation and evaluation require additional effort. A valid evidence link improves traceability but does not guarantee that the model's interpretation is correct.

**Alternatives considered:** Free-form text alone is rejected for the initial workflow because it is harder to validate and review.

## ADR-007: Separate development and production-like environments

**Status:** Accepted for planned deployment

**Context:** The roadmap calls for engineering/experimentation and controlled demonstration/deployment validation environments.

**Decision:** Plan distinct development and production-like resource scopes, configuration, and identities. Keep production-like explicitly non-production unless a separate governance process approves otherwise.

**Consequences:** Environment separation improves testing discipline but introduces cost and configuration management. Exact Azure resource boundaries are to be determined in Terraform design.

**Alternatives considered:** A single shared environment is simpler initially but weakens isolation and deployment validation.

## ADR-008: Defer enterprise integrations until their data and access contracts are approved

**Status:** Accepted

**Context:** Azure Monitor, Sentinel, Resource Graph, and AI Search are potential future integrations, but source-specific permissions and data handling are not yet established.

**Decision:** Use synthetic evidence for the MVP. Add real integrations only after identifying owners, approved queries, read scopes, data classification, freshness, retention, audit requirements, and failure behavior.

**Consequences:** The first demo avoids unsupported assumptions about customer access. Later connectors require separate tests and security review.

**Alternatives considered:** Enabling every listed integration in the first release is rejected as unnecessarily broad and difficult to govern.

## Open decisions

- Which hosting service, network topology, and private connectivity model meet the eventual requirements?
- Which Microsoft Foundry model, region, API, and safety configuration are appropriate?
- What data classifications, retention/deletion periods, and residency constraints apply?
- What identity roles and authorization scopes are required for responders and operators?
- Is Azure AI Search needed for the MVP, and how will source ACLs and freshness be preserved?
- Which service-level, recovery, support, and cost objectives should be approved?
- What evaluation rubric and minimum release gates will be used for model changes?

## Related documents

- [Business Case](business-case.md)
- [Customer Requirements](customer-requirements.md)
- [Architecture](architecture.md)
- [Security Design](security-design.md)

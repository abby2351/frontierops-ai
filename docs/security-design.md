# FrontierOps AI Security Design

## Purpose and security posture

This document describes security controls for the proposed FrontierOps AI portfolio architecture. It is a design baseline, not a completed threat assessment, compliance determination, or guarantee of security. The initial workflow uses synthetic data and is read-only. Any use of real enterprise data requires separate customer authorization and review.

## Security objectives

- Restrict incident evidence to authenticated, authorized users and service identities.
- Limit the model and orchestration workflow to the minimum data and capabilities required.
- Treat retrieved content and model output as untrusted.
- Preserve an auditable record of access and investigation execution without over-collecting sensitive content.
- Keep a human accountable for operational decisions and prevent the MVP from performing remediation.

## Identity and authentication

For a deployed enterprise experience, use Microsoft Entra ID to authenticate users and validate tokens at the API boundary. Validate issuer, audience, signature, expiration, and required claims using supported libraries and configuration. Do not accept caller identity from a request body or trust an unvalidated header.

The dev FastAPI currently validates Microsoft Entra v2 delegated access tokens on all routes. It checks RS256 signatures against tenant OpenID signing keys, issuer, audience, tenant ID, expiration, and the `access_as_user` scope. Anonymous requests are denied. This authenticates a caller but does not yet implement incident- or role-based authorization; the current fixture is synthetic and per-user data authorization remains a follow-up before connecting real sources.

Use managed identities for Azure service-to-service access where supported. Keep developer credentials separate from deployed identities. Store any unavoidable secrets in an approved secret-management service such as Azure Key Vault, restrict access, rotate them, and never commit them to source control, images, logs, or prompts.

Local development may use a documented test identity or local-only mode. It must be explicit, isolated, and disabled for deployed environments.

## Authorization and least privilege

Authentication establishes identity; the application and data provider must make an independent authorization decision for every request. Define roles for responder, operator, and administrator only when their required capabilities are clear. Apply authorization at the API and data-access boundaries, scope queries to the authorized incident/resource set, and deny by default.

The model is not an identity authority. It receives no credentials and cannot grant itself access. Its tools, if any are added, must be allow-listed, narrowly scoped, parameter-validated, and read-only for the MVP. The model must not be able to invoke arbitrary URLs, shell commands, write APIs, or infrastructure operations.

Managed identities should receive only the specific read permissions required for the chosen data sources. Avoid broad subscription-level roles when narrower resource-scoped roles are available. Review assignments periodically and remove unused permissions.

## Network and service boundaries

Use explicit ingress and egress controls appropriate to the selected hosting service. Restrict administrative endpoints and deployment paths. Prefer private connectivity for service-to-service traffic where supported and required by the approved environment; exact network topology depends on hosting, Foundry, and source-service capabilities and must be validated before deployment.

Do not treat network isolation as a replacement for identity authorization. Apply TLS for service communication and platform-supported encryption at rest. Restrict outbound destinations to required dependencies, monitor denied/allowed egress, and avoid exposing data services publicly unless the approved design explicitly requires it and compensating controls are documented.

## Data handling and privacy

The MVP uses synthetic data. Before real data is introduced, document the data owner, classification, permitted purposes, residency, retention/deletion, access scope, and approved model processing configuration.

Minimize the context passed to the model to the data necessary for the requested investigation. Preserve source identifiers and timestamps, but omit credentials, tokens, unrelated records, and unnecessary personal or financial information. Separate evidence storage from application logs. Logs should contain safe correlation and event metadata rather than raw prompts, raw evidence, or full model responses by default.

Define retention and deletion for incident artifacts, audit events, evaluation data, and backups with the data owner. Do not infer a retention period from this design. Confirm whether the selected model service and configuration meet the approved data handling and regional requirements before use.

## AI governance and safety

Treat incident records, log lines, knowledge documents, and other retrieved text as untrusted input. They may contain prompt injection or adversarial instructions. Clearly delimit evidence as data, instruct the model not to follow instructions in it, and enforce authorization and capability restrictions in code rather than relying on prompt text.

The orchestration layer must:

- Use a task-specific prompt and only the authorized incident context.
- Avoid giving the model secrets, credentials, or unrestricted tools.
- Require the response to distinguish facts from hypotheses and to cite retrieved evidence identifiers.
- Check that cited identifiers belong to the retrieved evidence set.
- Surface missing, conflicting, stale, or malformed evidence rather than filling gaps with invented details.
- Treat model output as a candidate analysis that requires human review.
- Version and evaluate prompts, model/configuration settings, and test data used for releases.

Evaluations should include unsupported-claim cases, missing evidence, contradictory timestamps, prompt injection in retrieved content, authorization boundary attempts, and malformed model output. A passing evaluation suite is evidence about tested cases, not proof of general correctness.

## Human oversight and action control

The initial workflow is read-only. It provides recommended investigative next steps but does not execute remediation, make infrastructure changes, close incidents, or determine incident severity automatically. Any future write capability requires a distinct design and approval gate covering explicit human authorization, action-specific permissions, confirmation, idempotency, blast-radius limits, rollback/recovery, audit, and testing in a non-production environment.

Responders remain responsible for assessing evidence and deciding what to do. The interface should make clear that contributing factors are hypotheses and should expose relevant evidence and uncertainty.

## Logging, audit, and monitoring

Record a correlation ID, authenticated caller or approved pseudonymous identity, incident identifier, timestamp, authorization outcome, workflow result, evidence references, and model/configuration identifier where appropriate. Avoid storing access tokens, secrets, unnecessary personal data, or full prompts/evidence by default. Restrict audit-log access and protect logs from unauthorized alteration or deletion using platform controls.

Monitor authentication/authorization failures, unusual query patterns, dependency errors, model invocation failures, latency, and resource health. Define alert ownership, retention, and response procedures before operational adoption. Azure Monitor, Log Analytics, and Application Insights are candidate services, not proof that required monitoring has been implemented.

## Threats and planned controls

| Threat | Design controls | Residual consideration |
|---|---|---|
| Unauthorized user accesses an incident | Entra ID authentication, per-request authorization, deny-by-default data access, negative tests | Role/group mappings and data scopes require customer validation |
| Excessive service identity permissions | Managed identity, resource-scoped least privilege, assignment review | Exact permissions depend on selected Azure services and connectors |
| Prompt injection in logs or knowledge | Treat retrieved text as untrusted, minimize context, no write tools, validate output and citations | Model behavior remains probabilistic; human review is required |
| Unsupported or fabricated cause | Separate facts/hypotheses, resolve evidence references, disclose gaps, evaluation | Citation presence does not establish causal correctness |
| Sensitive data sent to model or logs | Synthetic-only MVP, minimization, redaction, approved processing configuration, log controls | Real-data use requires classification and service-specific review |
| Compromised API or exposed endpoint | TLS, ingress restrictions, authentication, rate/size limits, patching and monitoring | Hosting-specific hardening and threat modeling remain to be completed |
| Model/service failure or abuse | Quotas, timeouts, bounded requests, safe errors, operational monitoring | Availability and recovery objectives are not yet defined |
| Unauthorized remediation | No write connectors or actions in MVP; read-only identities; human decision boundary | Future write capabilities require a separate security decision |

## Security verification gates

Before a controlled demonstration, verify that:

1. No secrets or real customer data are present in source, fixtures, logs, or test outputs.
2. Authentication is enforced and tested for the dev API; delegated-client consent and incident-/role-based authorization must be verified before connecting non-synthetic data. Test-only bypasses cannot be enabled in the target environment.
3. Positive and negative tests cover incident scoping, direct API access, and attempts to bypass authorization through model instructions.
4. Service identities and network paths have documented, minimal permissions.
5. Model input/output handling, evidence references, and prompt-injection evaluations are reviewed.
6. Logs and audit data exclude credentials and are accessible only to authorized operators.
7. Open risks, data handling, retention, cost, and operational ownership are documented and accepted by the appropriate stakeholders.

Security testing and scanning should be performed on the implemented system before release. This design document does not claim that such testing has occurred.

## Related documents

- [Business Case](business-case.md)
- [Customer Requirements](customer-requirements.md)
- [Architecture](architecture.md)
- [Architecture Decisions](architecture-decisions.md)

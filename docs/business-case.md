# FrontierOps AI Business Case

## Executive summary

FrontierOps AI is a portfolio-scale design for helping an operations team investigate application and infrastructure incidents using evidence from otherwise disconnected operational sources. It combines a bounded AI investigation workflow with human review, source-linked evidence, and auditable actions.

The initial demonstration focuses on `INC-2027-001`, a fictional application performance degradation after an infrastructure deployment. It uses synthetic incident and telemetry data only. The project is not an operational financial-services system, does not claim production readiness, and does not automate remediation.

## Customer context and problem

The illustrative customer is a fictional financial-services organization. Operations responders are assumed to work across separate monitoring, logging, security, deployment, and knowledge systems. During an incident, they must manually locate relevant records, establish a timeline, correlate changes with symptoms, consult troubleshooting guidance, and document their findings.

This fragmented workflow can contribute to:

- Longer time to assemble a trustworthy incident picture.
- Repeated searches and context switching across tools.
- Inconsistent investigation notes and handoffs.
- Weak traceability between a conclusion and its supporting evidence.
- Delayed escalation when responders cannot quickly distinguish known facts from hypotheses.

These are problem hypotheses for customer discovery, not verified claims about a real organization. Discovery should establish the current process, affected roles, pain points, data-access constraints, and an agreed baseline before attributing cost or expected savings.

## Proposed solution

The MVP accepts an incident identifier, retrieves a bounded synthetic incident record and related operational evidence, and asks an investigation agent to produce a structured, evidence-grounded report. The report separates observed facts from potential contributing factors, cites the evidence used, identifies gaps and uncertainty, and recommends next steps for a human responder.

The initial experience is read-only. It does not execute remediation, change infrastructure, close incidents, or make security decisions on behalf of an analyst. A future enterprise implementation could integrate approved operational sources, subject to customer authorization, security review, privacy review, and data-governance decisions.

## Users and stakeholders

| Stakeholder | Need or concern |
|---|---|
| Incident responder / SRE | Faster evidence collection, a useful timeline, and actionable but reviewable findings |
| Operations lead | Consistent investigations, clear handoffs, and measurable workflow improvement |
| Security and identity teams | Least privilege, explicit authorization, auditability, and controlled data paths |
| Platform / cloud engineering | Supportable deployment, observability, and repeatable infrastructure |
| Risk, privacy, and compliance stakeholders | Appropriate data handling, retention, access, and human accountability |
| Project owner / portfolio reviewer | A credible end-to-end demonstration with explicit scope and limitations |

## Expected value and measurement

The value hypothesis is that evidence gathering and report preparation can take less responder effort when relevant context is assembled and summarized consistently. The project will test this hypothesis; the targets below are aspirational portfolio targets from the README, not measured outcomes or customer commitments.

| Measure | Initial target | Measurement approach |
|---|---:|---|
| Investigation effort | 30% reduction | Compare median active responder time on a representative, repeatable task against a documented manual baseline |
| Evidence-grounded answers | At least 90% | Blind rubric-based review of sampled factual claims for source support and citation accuracy |
| Authorization tests | 100% pass | Run negative and positive authorization tests for defined roles and resources |
| Deployment success | At least 95% | Successful controlled deployment runs divided by eligible runs; define the run population before measuring |
| Critical security findings at release | 0 | Report the scope, tools, date, and severity policy for each assessment; this is not proof of absence of risk |
| Demonstration scenarios | 3 of 3 | Complete the three synthetic scenarios defined in the README using repeatable acceptance checks |

For any time-reduction claim, compare equivalent tasks, use the same start/stop rules, include report verification time, and record sample size and variability. Do not present synthetic benchmark results as customer production outcomes.

## Scope and boundaries

### In scope for the first demonstration

- Synthetic incident `INC-2027-001` and synthetic supporting evidence.
- Read-only evidence retrieval and an AI-generated investigation summary.
- Potential contributing factors explicitly labeled as hypotheses.
- Evidence references, uncertainty, gaps, and recommended human next steps.
- Audit records sufficient to explain the investigation workflow.

### Out of scope for the first demonstration

- Access to real customer, payment, account, or production telemetry.
- Autonomous or one-click remediation, deployment, or incident closure.
- A production service-level commitment or regulated-workload approval.
- Claims that the agent determines root cause without human validation.
- Enterprise integrations unless separately authorized and implemented.

## Costs, benefits, and risks

Potential benefits include reduced repetitive evidence gathering, more consistent investigation records, and improved traceability. The design also incurs Azure hosting, model inference, search, monitoring, storage, and engineering costs. Those costs depend on region, service configuration, usage, retention, and model choice; they must be estimated with current pricing and an agreed workload before deployment.

Key risks include unsupported model conclusions, irrelevant or incomplete evidence, unauthorized access, sensitive data exposure, prompt injection in retrieved content, and hidden operational cost. Controls and residual risks are documented in [Security Design](security-design.md); architecture constraints and limitations are in [Architecture](architecture.md).

## Assumptions and discovery questions

The following assumptions require validation before the design is treated as a customer solution:

1. Which responder roles perform the investigation, and what are their actual handoffs?
2. Which incident categories are frequent and costly enough to prioritize?
3. What baseline measures are acceptable, and how will responder effort be recorded?
4. Which operational sources may be queried, by which identities, and under what approval?
5. What data classification, residency, retention, and deletion rules apply?
6. What evidence and explanation do responders need to trust or reject an AI-generated hypothesis?
7. What availability, latency, accessibility, and support expectations apply?
8. Which business owner approves the value measures and the production-readiness gate?

## Decision gate

Proceed beyond the portfolio demonstration only after stakeholders validate the problem and baseline, define approved data sources and access policies, review the security and privacy design, estimate service costs, and approve operational ownership. These documents describe a proposal and do not constitute customer approval.

## Related documents

- [Customer Requirements](customer-requirements.md)
- [Architecture](architecture.md)
- [Architecture Decisions](architecture-decisions.md)
- [Security Design](security-design.md)

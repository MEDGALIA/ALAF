---
id: 2e9b6b2d
resource_name: RDA Data Director Agentic AI Blueprint
url: https://www.rd-alliance.org/groups/data-director-agentic-ai-blueprint/outputs/data-director-agentic-ai-tool-blueprint/
summarized_date: 2026-11-19
summarized_by: Claude Sonnet 5; Patricia Buendia
reviewed_by: "@pbuendia"
---

This RDA-Microsoft community specification (v1.0, dated August 2026, with the endorsed edition published on 3 September 2026) defines the Data Director, an agentic AI tool that helps researchers prepare and deposit FAIR-aligned research data. This summary covers only what is relevant to ALAF's scope: evaluating agentic system architecture and implementations used on scientific research data. It does not write policy, so the FAIR/CARE substantive content, RDA governance mechanics, and operational/business guidance are skipped. The architecture principles, non-functional requirements, and evaluation framework are the parts directly reusable as evaluation criteria.

## Architecture principles relevant to evaluating an agentic system

Of the Blueprint's 14 principles, these map directly onto system-architecture evaluation rather than FAIR/CARE policy:

- **Security by Design (P3)**: encryption, role-based access, and audit logging must be the default configuration, not opt-in.
- **Human in the Loop (P4)**: no consequential or irreversible action proceeds without explicit human approval, with human-in-the-loop and human-on-the-loop oversight modes documented per workflow.
- **Full Traceability (P5)**: every agent action and output must be traceable to its inputs, agent version, and human authorization, recorded as a directed graph using a standard such as PROV-O.
- **Data Sovereignty (P10)**: residency requirements extend beyond the dataset itself to AI processing, logs, temporary files, backups, and embeddings.
- **Deploy Anywhere (P11)**: the tool must not require cloud infrastructure as a prerequisite; a minimum viable deployment must exist for resource-constrained environments.
- **Built to Last (P13)**: external dependencies (repositories, PID services) must not become single points of failure; workflows must queue or pause rather than fail silently when one is unavailable.

## Non-functional requirements usable as evaluation criteria

Section 7.2 defines measurable quality standards, several of which are directly applicable to assessing any agentic system touching research data, not just this one:

- **C1 Security / C4 Sovereignty**: requires encryption, role-based audit access, and jurisdiction-constrained storage and processing.
- **C2 Privacy**: the agent's role is to detect and flag potential identifiers and pause the workflow, not to anonymize or deidentify autonomously. Anonymization remains a human, context-specific decision.
- **C12 Data Governance / C13 AI Governance**: requires machine-readable governance policies; every agent action must be logged and attributable to a named agent identity, with irreversible actions (deletion, autocompletion) blocked by default without explicit human confirmation.
- **C14 Explainability**: every AI-generated output needs a human-readable explanation; override rights must be role-gated, not open to all users.
- **C15 Data and Metadata Quality**: AI-generated output must meet the same curation standard as manually produced records; low-quality or generic output must be flagged for mandatory human review before submission.

## Reference architecture

Section 9 lays out a layered architecture (presentation, application, AI, data, platform/integration) with named agent roles: Planning, Linking, Metadata, Repository, Provenance, and Validation agents, each with a defined scope. The platform layer names a dedicated Identity Management component, the authentication/authorization backbone for users, services and agents, a concrete architectural answer to C13's agent-identity requirement. This is a worked example of decomposing an agentic system into auditable components, useful when assessing other VT Radar entries' architecture diagrams.

## Why this resource carries its three checklist tags

- **Model Routing and Data Retention**: P9 and C12 cover institutional retention policy; P10 and C4 cover residency. A model provider's actual retention setting still needs that provider's own source as evidence.
- **Service Identity and Delegated Access**: C1, C13 and the Identity Management component in Section 9.6 connect access control and agent attribution to a concrete architecture piece, covered above under `Reference architecture`.
- **Outbound Data Controls**: C2 covers minimising sensitive output; C4 and P10 cover where data may be processed or transferred. The Blueprint states the requirement but leaves verifying each outbound route to the implementation.

## Evaluation framework and its caveats

Section 10 is the most directly reusable part for ALAF's own evaluation practice. Two points carry over directly:

1. **Schema compliance does not confirm semantic correctness.** A metadata record can validate against a schema while still being factually wrong. The Blueprint has no benchmark yet for catching this beyond cross-source consistency checks (flagging when a generated field contradicts its source record).
2. Each requirement is explicitly marked as either measurable now (testable through automated checks, audits, or load testing) or not yet measurable, with the gap attributed either to missing tooling/benchmarks or to needing direct human/stakeholder input. This measurable/not-yet-measurable split is a reusable pattern for writing evaluation criteria into other VT Radar entries describing agentic tools.

## What this resource does not do

The Blueprint leaves three things unresolved at v1.0: what "acceptable" AI-generated metadata quality looks like (no community-agreed benchmark exists), a CARE-principles evaluation methodology, and affordability/environmental-impact measurement. It is a specification for what an agentic system should do and how it should behave, not a certified or audited implementation.

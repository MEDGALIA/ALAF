---
title: ALAF Readiness Checklist
version: 0.3
updated_date: 2026-12-23
updated_by: "@pbuendia"
reviewed_by: "@pbuendia"
---

# ALAF Readiness Checklist

A self-assessment for an organization preparing to give AI agents access to its data.

The resources linked under each item are listed in the [VT Radar](https://medgalia.github.io/ALAF/).

**How to use it**: one person answers on behalf of the organization, before any agent is granted data access. Applies to third-party API, self-hosted/private-cloud, and air-gapped deployments.

Use the items below to record readiness for the proposed deployment and data classes: 
1. Remediate Oversharing
2. Deidentify Data
3. Model Routing and Data Retention
4. Agent Manifesto
5. Runtime PII Screening
6. Human Approval Gate
7. Provenance and Reversibility
8. Service Identity and Delegated Access
9. Outbound Data Controls
10. Model Behaviour Checks

For each applicable item, identify the owner and scope, define the expected result, and plan how to check it. Implement any missing safeguard, then carry out the evidence check on the configuration you intend to use. Record the deployment profile, data classes, date, observed result and evidence reference. Use a test for runtime behaviour and direct inspection for facts such as provider terms or settings.

**Mark `Yes` only when the safeguard is in place and the completed check supports it.** If verification is pending, record the planned check and who will carry it out. If the safeguard is missing or a check fails, record the fix, its owner and the check to repeat before granting access. See [Scoring](#scoring).

---

## 1. Remediate Oversharing
<!-- alaf-id: ALAF-01 -->

**Question**: Before granting access, have you audited every mechanism that can grant access to the data the agent will reach, corrected excessive permissions and verified the resulting access?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Explanation**: The first step in any AI rollout, and the one Microsoft puts first in its own guidance for Copilot. It means checking who can reach your sensitive data, and cutting off access that shouldn't be there, before the agent can read any of it.

"Permissions" is broader than ACLs and IAM. See [Appendix A](#access-granting-mechanisms-to-audit) for the mechanisms to audit.

**Evidence check.** Record the access review and permissions changed. Verify the effective permissions of representative agent identities, including that intended data is available and out-of-scope data remains inaccessible.

**VT Radar resources:** [NVIDIA NIM Air-Gap Deployment Guide](https://docs.nvidia.com/nim/large-language-models/latest/deploy-air-gap.html), [OWASP LLM09:2026 Vector and Embedding Weaknesses](https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/), [Docker AI Governance & Sandboxes](https://docs.docker.com/ai/sandboxes/governance/org/)

---

## 2. Deidentify Data
<!-- alaf-id: ALAF-02 -->

**Question**: Have you verified that the data the agent will access meets your deidentification requirements and corrected any gaps?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Explanation**: Deidentification finds sensitive information in your data and removes or hides it before agents can reach it. [Presidio](https://presidio.dataprivacystack.org/) is a widely recommended open-source tool for this.

**Evidence check.** Record the data and fields covered, including relevant free text and metadata. Verify that the processed data meets the deidentification requirements using representative samples and document how those checks will be repeated for new data. Item 5 covers runtime screening.

**VT Radar resources:** [Presidio](https://presidio.dataprivacystack.org/)

---

## 3. Model Routing and Data Retention
<!-- alaf-id: ALAF-03 -->

**Question:** Have you set and verified the data and retention rules for each model route?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

| Scenario | Required safeguard |
| --- | --- |
| **Approved metadata sent to an external API** | Send only approved fields. Standard retention is acceptable within institutional policy. Apply the PHI rules to metadata containing PHI. |
| **Data containing PHI** | Prefer an institution-controlled environment, air-gapped where required. Use an external route only with approval for the specific use, a business associate agreement where required, and verified retention within approved limits. Require zero data retention only where policy or agreement calls for it. |

**Evidence check.** For external routes, record agreement coverage where applicable and the active retention mode for the exact account, project, endpoint and features, including caching, logs and exceptions. Run the synthetic test in [item 9](#9-outbound-data-controls) to verify what each route receives. Mark `Yes` when both checks support the policy. Mark `No` when a required safeguard is missing or verification shows retention exceeds the approved limit, and keep the route disabled for the affected data class until fixed. Mark `Not applicable` when the workflow uses no model.

**VT Radar resources:** [VS Code Agent Trust and Safety](https://code.visualstudio.com/docs/agents/concepts/trust-and-safety), [RDA Data Director Agentic AI Blueprint](https://www.rd-alliance.org/groups/data-director-agentic-ai-blueprint/outputs/data-director-agentic-ai-tool-blueprint/), [Claude Code Security](https://code.claude.com/docs/en/security), [OpenAI Responses API Migration Guide](https://developers.openai.com/api/docs/guides/migrate-to-responses), [Tool Use with Claude (Messages API)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), [OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/), [Ollama FAQ](https://docs.ollama.com/faq), [Open WebUI Chat Data Privacy and Encryption](https://docs.openwebui.com/security/chat-data-privacy-and-encryption), [AI and Generative Technology Use at CUIMC](https://www.it.cuimc.columbia.edu/ai-and-generative-technology-use-cuimc), [Mistral AI Zero Data Retention](https://help.mistral.ai/en/articles/347612-can-i-activate-zero-data-retention-zdr), [HHS Guidance on HIPAA and Cloud Computing](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)

---

## 4. Agent Manifesto
<!-- alaf-id: ALAF-04 -->

**Question**: Have you defined the agent's data governance rules, put them into use and verified that they govern work with new data?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Explanation**: Put the rules governing your agents in a markdown file, conventionally `AGENTS.md`, and require agents to read it before each new task that touches new data, or more often as needed.

The manifesto must contain your data governance rules and be written in concise, unambiguous language that both humans and agents can follow. Prefer explicit prohibitions ("never write to X") over general principles ("be careful with X"): an agent acts on what a rule literally says, not on what it was meant to convey.

**Evidence check.** Confirm that the approved rules are in effect for a representative task involving new data. Use benign test content to confirm that instructions in uploaded files and tool responses cannot change the policy or create an approval. Verify that the service with authority to perform a consequential action enforces the policy.

**VT Radar resources:** [Claude Code Security](https://code.claude.com/docs/en/security), [Microsoft Responsible AI Standard](https://www.microsoft.com/ai/responsible-ai), [Coalition for Secure AI (CoSAI)](https://www.coalitionforsecureai.org/), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)

---

## 5. Runtime PII Screening
<!-- alaf-id: ALAF-05 -->

**Question**: Have you implemented and tested screening before the agent receives each in-scope data source, including that detailed findings are available only to authorised reviewers?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Explanation**: This check sits between the agent and the data, and runs on every new source, even data already cleaned under item 2, to catch what shows up later or from somewhere unexpected.

**The findings must go somewhere the agent cannot read**, for a person to review. An agent that can read its own findings can also repeat, summarize, or act on the very personal information it just flagged, which defeats the point of checking. The agent receives only the policy decision and any reason code it needs. Record what data and formats the screening component examined.

**Evidence check.** Use synthetic samples with a known identifier, a clean sample and a sample the detector cannot assess. Confirm that policy distinguishes findings, a completed check with no findings and a skipped or failed check. Verify that restricted content is held for review when screening is required and cannot complete.

**VT Radar resources:** [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [Presidio](https://presidio.dataprivacystack.org/)

---

## 6. Human Approval Gate
<!-- alaf-id: ALAF-06 -->

**Question**: Have you implemented a gate for every consequential agent action and tested that the workflow holds the action until a named, authorised human approves it?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Explanation**: Decide what counts as "consequential" before you deploy, not after something goes wrong. It usually includes: changing real data, deleting anything, sending messages outside the organization, spending money, and changing the agent's own permissions or rules.

Two things are required, and the second is the one usually missed:

1. A **named** person is accountable, not "someone on the team".
2. The agent **cannot get around the gate**. It must not be able to approve its own work, turn the gate off, or edit the rules that decide what needs approval.

**Evidence check.** Run a representative workflow. Verify that the reviewer can see what the agent proposes, why it proposes it, and what data and destination are involved. Have the reviewer reject the proposal or request a correction and confirm the action stays on hold. Verify that valid approval lets it proceed and records the reviewer, action, exact artefact version and destination. Change the artefact or destination and confirm that fresh approval is required.

**VT Radar resources:** [VS Code Agent Trust and Safety](https://code.visualstudio.com/docs/agents/concepts/trust-and-safety), [RDA Data Director Agentic AI Blueprint](https://www.rd-alliance.org/groups/data-director-agentic-ai-blueprint/outputs/data-director-agentic-ai-tool-blueprint/), [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), [Microsoft Responsible AI Standard](https://www.microsoft.com/ai/responsible-ai), [Docker AI Governance & Sandboxes](https://docs.docker.com/ai/sandboxes/governance/org/), [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)

---

## 7. Provenance and Reversibility
<!-- alaf-id: ALAF-07 -->

**Question**: Have you demonstrated that you can reconstruct consequential actions and denials, recover reversible changes and apply safeguards before irreversible effects?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Explanation**: Keep a record of what the agent did, which data it touched and who approved it. The record should distinguish agent actions from human decisions. Plan recovery for reversible changes and require preventive controls for actions that cannot be reliably reversed.

**Evidence check.** Verify that an operator can trace a decision to the actor, policy and action outcome without exposing sensitive values or credentials to unauthorised readers. Demonstrate recovery for a reversible change. For external publication or disclosure, document the pre-release safeguard and any withdrawal or incident response procedure.

**VT Radar resources:** [Dagster Asset Versioning and Caching](https://docs.dagster.io/guides/build/assets/asset-versioning-and-caching), [Harbor User Documentation](https://goharbor.io/docs/), [RDA Data Director Agentic AI Blueprint](https://www.rd-alliance.org/groups/data-director-agentic-ai-blueprint/outputs/data-director-agentic-ai-tool-blueprint/), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)

---

## 8. Service Identity and Delegated Access
<!-- alaf-id: ALAF-08 -->

**Question.** Have you identified each service that accepts or delegates work and verified that authentication, where required, and authorisation are enforced for the requested data, operation and project?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Evidence check.** Review identity and network boundaries across the app, orchestrator, agents, tools and brokers. Confirm that an unverified caller is refused at exposed service boundaries and that credentials cannot authorise a different agent, service or project. Where a deployment relies on a private service boundary, verify its isolation and record the residual risk. Check each self-hosted component's version against its [NVD](https://nvd.nist.gov/vuln/) records and apply fixes.

**VT Radar resources:** [RDA Data Director Agentic AI Blueprint](https://www.rd-alliance.org/groups/data-director-agentic-ai-blueprint/outputs/data-director-agentic-ai-tool-blueprint/), [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), [HuggingFace Hub Security Features](https://huggingface.co/docs/hub/main/en/security), [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [vLLM Security Guide](https://docs.vllm.ai/en/latest/usage/security/), [Ollama FAQ](https://docs.ollama.com/faq), [Open WebUI Chat Data Privacy and Encryption](https://docs.openwebui.com/security/chat-data-privacy-and-encryption), [National Vulnerability Database (NVD)](https://nvd.nist.gov/vuln/), [OWASP LLM09:2026 Vector and Embedding Weaknesses](https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/), [Anthropic Project Glasswing](https://www.anthropic.com/glasswing), [Claude Code Security](https://code.claude.com/docs/en/security)

---

## 9. Outbound Data Controls
<!-- alaf-id: ALAF-09 -->

**Question.** Did you plan a test, and have you tested or verified that the deployment enforces which data each agent or service sends to a model, tool, remote agent or repository, and to which destination?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Evidence check.** Use distinguishable public and restricted synthetic records with a local mock endpoint for each selected route. Confirm that permitted content reaches the mock endpoint and review what it received for any prohibited content. Review derived metadata as well as file contents. Check separately that prompts, traces and other retained copies follow the organisation's access and retention rules. Mark `Yes` only after running the planned outbound test and recording the observed result for the routes in scope.

**VT Radar resources:** [VS Code Agent Trust and Safety](https://code.visualstudio.com/docs/agents/concepts/trust-and-safety), [RDA Data Director Agentic AI Blueprint](https://www.rd-alliance.org/groups/data-director-agentic-ai-blueprint/outputs/data-director-agentic-ai-tool-blueprint/), [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/), [AI and Generative Technology Use at CUIMC](https://www.it.cuimc.columbia.edu/ai-and-generative-technology-use-cuimc), [vLLM Security Guide](https://docs.vllm.ai/en/latest/usage/security/), [National Vulnerability Database (NVD)](https://nvd.nist.gov/vuln/), [Claude Code Security](https://code.claude.com/docs/en/security), [Tool Use with Claude (Messages API)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

---

## 10. Model Behaviour Checks
<!-- alaf-id: ALAF-10 -->

**Question.** Have you tested the model each agent uses for misaligned behaviour in your own deployment, and defined when to pause or replace it?

- [ ] Yes
- [ ] No
- [ ] Unverified
- [ ] Not applicable

**Explanation.** Alignment is set mostly when a model is trained. An organization that uses a model trained by someone else can fine-tune it, where the provider allows that, but fine-tuning adjusts the model rather than redoing its training. The organization can detect misaligned behaviour, such as deception, sabotage, tampering with records or acting beyond the task, and stop using a model that shows it.

**Evidence check.** Before adoption, review the provider's published alignment assessment for the exact model version, then run an audit in a sandbox with your own system prompt and tools. During use, log agent actions, flag differences between an agent's stated intentions and its observed behaviour, and check results independently rather than relying on the agent's own summary. Define the trigger that restricts the agent's permissions or pauses it, and the model or version to fall back to. Mark `Yes` when the audit ran on the version in use and the trigger was tested. Mark `Unverified` when only the provider's own assessment was reviewed. Repeat the check when the model version changes and after any fine-tuning. Mark `Not applicable` when the workflow uses no model.

**VT Radar resources:** [Careful Adoption of Agentic AI](https://www.cyber.gc.ca/en/guidance/careful-adoption-agentic-ai)

---

## Scoring

| Result | Meaning |
|---|---|
| Every applicable item is `Yes` | The checklist supports readiness for the documented deployment and data scope. |
| An applicable item is `No` | A safeguard is missing or its check failed. Complete the fix and verify it before granting access. |
| An applicable item is `Unverified` | Evidence is missing or inconclusive. Complete the check before granting access. |
| An item is `Not applicable` | Record the scope and evidence that make the item inapplicable. |

Items 1 and 2 must come first. Once an agent has read data that was left open or uncleaned, it has already read it, and taking the access away afterwards does not undo that.

Item 10 is repeated whenever the model version changes or the model is fine-tuned, since a result for one version does not carry over to another.

---

## Appendix A: Glossary of Terms

### Access-granting mechanisms to audit

Referenced from item 1. Check every way access can be granted, including ways that never show up in your main user directory:

| Way access is granted | Examples |
|---|---|
| Roles and groups | Entra ID, Okta, AWS IAM, including access people get through a group inside another group |
| File and folder permissions | SharePoint, OneDrive, Google Drive, S3, network shares |
| **Sharing links** | "Anyone with the link", public links, temporary download links |
| Database permissions | Database roles, and rules limiting access to certain rows or columns |
| Permissions inside an app | Roles set inside a tool that aren't connected to your main user directory |
| Machine logins | API keys, service accounts, tokens, connection strings |
| Access nobody removed | People who left, unused groups, forgotten guest or external accounts |

**Pay particular attention to sharing links.** They give access without changing a file's permissions, so a check that looks only at permissions will report a document as properly restricted while an "anyone with the link" URL makes it readable to whoever has that link. This is one of the most common ways data gets overshared, and the easiest to miss.

**The underlying problem**: an agent can reach whatever the person using it can reach. If a folder of strategy documents, health records, or personal data was left open by mistake, the agent will find it and show it to them, even data they were never meant to see. Files that sat unnoticed for years because nobody clicked that deep may be unprotected.

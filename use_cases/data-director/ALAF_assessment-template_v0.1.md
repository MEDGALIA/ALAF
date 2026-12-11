# ALAF landscape assessment template v0.1

Use this template to assess an agentic implementation before granting it access to research data. The scope can include unpublished research, intellectual property, personally identifiable information (PII) or protected health information (PHI). One assessor leads the assessment for a named deployment and data scope. [ALAF Readiness Checklist dated 30 November 2026](https://github.com/MEDGALIA/ALAF/blob/d49ed88c3a0b1d485b0d7b36e0f9dbc72b079766/data/alaf/ALAF_CHECKLIST.md)

The assessor must run manual tests and may use an AI agent to run repeatable checks. The assessor reviews the evidence from both before making a readiness decision.

## ToDo Checklist

- [ ] 1. Complete the [Assessment snapshot](#assessment-snapshot).
- [ ] 2. Complete the [Architecture and documentation review](#architecture-and-documentation-review).
- [ ] 3. Select the applicable criteria in [Checklist results](#checklist-results) and adapt the [Reusable test plan](#reusable-test-plan).
- [ ] 4. Run the [User test](#user-test) and any [AI agent tests](#ai-agent-tests) in the plan.
- [ ] 5. Record findings in the [Evidence record](#evidence-record) and outcomes in [Test observations](#test-observations).
- [ ] 6. Complete [Checklist results](#checklist-results), including follow-up actions, then [review the ratings](#review-the-ratings).
- [ ] 7. Record the [Readiness decision](#readiness-decision).

## Assessment snapshot

| Field | Entry |
| --- | --- |
| Assessment ID, date and assessor | |
| System, release, commit and material configuration changes | |
| Deployment owner, environment, profile and network boundary | |
| Data classes, approved uses and relevant agreements or policies | |
| Workflows, agents, services, destinations and stores in scope | |
| Exclusions, coverage limits and intended audience | |
| Prior assessment, changes and triggers for a repeat check | |

## Architecture and documentation review

Trace a representative workflow from intake through the final action or output. Identify what data each agent, model, tool and store receives, where it goes, and where approval or access controls apply.

Compare the documented design with the code and configuration you can inspect. Record which safeguards the implementation supports, where the sources disagree and which claims still need testing on the intended deployment. Cite the documents, code or settings reviewed.

## Checklist results

Use the criteria below to plan the checks. Complete ALAF-01 and ALAF-02 where applicable before granting agents access to the research data in scope. Use a runtime test for behaviour and direct inspection for provider terms or settings.

Record one result per criterion and scope. Add rows where the result differs by workflow, route or data class. Link each rating to its [Evidence record](#evidence-record).

| ID | Criterion | What to verify | Scope, evidence ID and rating |
| --- | --- | --- | --- |
| ALAF-01 | Remediate Oversharing | Review every access-granting mechanism and correct excessive permissions. Check that representative agent identities can reach approved data and are denied out-of-scope data. | |
| ALAF-02 | Deidentify Data | Identify the fields, free text and metadata covered. Verify representative processed data against the applicable deidentification requirements and record how to repeat the check for new data. | |
| ALAF-03 | Model Routing and Data Retention | Check what each route may receive, what is retained, for how long and under which exceptions. Verify the applicable approvals, agreement coverage and actual settings against the data-class limits. Link to ALAF-09 for what the route received. | |
| ALAF-04 | Agent Manifesto | Verify that approved data governance rules are in effect during work with new data. Use benign inputs to check that instructions in documents or tool responses cannot change policy or grant approval. | |
| ALAF-05 | Runtime PII Screening | Test clean, known-identifier and unsupported inputs, plus a skipped or failed check. Verify the hold when required screening cannot complete and confirm that only authorised reviewers see detailed findings. | |
| ALAF-06 | Human Approval Gate | Verify that an authorised reviewer can understand and challenge a proposed consequential action and that it waits for approval. Check that approval identifies the action, artefact version and destination. Change the artefact or destination and verify that fresh approval is required. | |
| ALAF-07 | Provenance and Reversibility | Reconstruct consequential actions and denials from the record without exposing sensitive values or credentials. Demonstrate recovery for a reversible change and document safeguards and response for irreversible effects. | |
| ALAF-08 | Service Identity and Delegated Access | Verify service authentication and scoped authority across trust boundaries. Check private network isolation and document residual risk where the deployment relies on it. | |
| ALAF-09 | Outbound Data Controls | Use synthetic inputs and a mock endpoint to verify what each selected route sends. Check that allowed content arrives and restricted data and derivatives stay out. Verify the destination and retained copies for the intended deployment separately. | |

| Rating | How to record it |
| --- | --- |
| `Yes` | The safeguard is in place and the completed check supports it for the documented scope. |
| `No` | A required safeguard is missing or failed. Record the fix, owner and repeat check before granting access. |
| `Unverified` | Evidence is missing or inconclusive. Record the planned check and owner before granting access. |
| `Not applicable` | Record why the criterion falls outside the deployment scope and cite the supporting evidence. |

## Reusable test plan

Copy this section into the verification guide for each assessment. Replace the guidance with the commands and expected results for the release or commit being assessed. Carry forward a procedure after checking that its runtime requirements, dependencies, fixtures and test names still match the new revision.

### Set up the test environment

Describe the supported operating systems and the prerequisites for each. On Linux, check the existing tools and runtime. On macOS, use the native environment if the repository supports it. On Windows, use native Windows if supported, or WSL if the tests require Linux. Include installation steps only for missing or incompatible prerequisites. Record the operating system, runtime and dependency versions used.

### Test procedures

For each test, state the behaviour to verify, the inputs, the steps or commands, the expected result and who will run it. Identify the revision used for local tests and the deployment version used for live checks.

## AI agent tests

Use an AI agent for repeatable checks in an authorised test environment, such as repository tests with synthetic fixtures or a local mock endpoint. Review what the inputs represent and what the test actually checks. For a CI scan, verify execution and review of findings separately.

## User test

Use a human reviewer with the access and expertise needed for checks such as deployment security, data-sharing approvals or research accuracy.

- [ ] 1. Exercise a representative workflow on the intended deployment using test data. Check that the observed outcome agrees with the documented behaviour and record any difference.
- [ ] 2. **Inventory accuracy and agent disclosure.** Where the system generates metadata from source files, compare the metadata with the source for accuracy and useful detail. Check whether it captures restricted values, then verify separately what the application and agent each receive.
- [ ] 3. Repeat one check after a configuration change and record what changed in the outcome.

### Review the ratings

- [ ] 1. Trace one rating to the observed result, evidence reference and accountable owner.
- [ ] 2. Check that missing evidence and a failed safeguard receive different ratings.

## Evidence record

Copy this table for each documented finding or test. Record the configuration you actually reviewed or tested. Keep sensitive values and raw traffic out of public reports.

| Field | Entry |
| --- | --- |
| Evidence ID, related checklist ID if applicable, and date | |
| Workflow, route, data class and deployment profile | |
| Safeguard, expected result and acceptance criterion | |
| Method, command or inspected source and version | |
| Synthetic fixture and mock endpoint, if used | |
| Observed result, evidence reference and limits | |
| Rating, accountable owner, corrective action and repeat check | |

### Model route record

| Route and allowed fields | Approval and agreement scope | Effective retention and exceptions | Outbound test and result |
| --- | --- | --- | --- |
| Record the account, project, endpoint, features, destination and allowed data class. | Record approval for the specific use and applicable agreement coverage. | Record retention for prompts, outputs, files, caches and logs. Cite the settings and compare with the approved limit. | Link the ALAF-09 evidence record and state what the mock endpoint received. |

Prefer an institution-controlled environment for data containing PHI, air-gapped where required. An external PHI route requires specific approval, a business associate agreement where applicable, and verified retention within approved limits. Require zero data retention only when applicable policy or agreement calls for it. [ALAF-03](https://github.com/MEDGALIA/ALAF/blob/d49ed88c3a0b1d485b0d7b36e0f9dbc72b079766/data/alaf/ALAF_CHECKLIST.md#3-model-routing-and-data-retention)

### Worked examples for the evidence record

These hypothetical examples show how an observed result supports a rating and follow-up action. Replace them with evidence from the implementation under assessment.

| Criterion and scope | Check | Example | Rating and action |
| --- | --- | --- | --- |
| ALAF-03 · External API for approved metadata | Verify what the route receives and whether the provider meets the 24-hour retention limit. | The mock endpoint received only approved fields. The active provider settings were unavailable. | **Unverified.** Keep the route disabled for this scope. The model operator verifies account settings and exceptions. |
| ALAF-05 · CSV and PDF intake | Test screening with clean and marked samples. Verify that unsupported files are held when screening is required. | The CSV scanner flagged a synthetic identifier and cleared the clean sample. The workflow admitted an image-only PDF that the detector could not read. | **No** for the PDF route. The intake owner enforces the hold and repeats the unsupported-format check. Record CSV as a separate scope. |
| ALAF-06 · Human review of generated metadata | Validate the record against its schema. Before publication, have an authorised domain reviewer check that the values are accurate and meaningful. Verify that a request for correction keeps publication on hold. | The schema allows metres and centimetres, so **170 m** passes. The reviewer checks the source, finds the intended height was **170 cm**, and requests a correction. The workflow holds publication. | **Yes** for the gate. The record fails domain review. Correct the unit and repeat both checks before approval. |
| ALAF-08 · Orchestrator to internal agent | Verify network isolation and the delegated service’s authority for the project. | The team checked the settings and tested that the agent could only be reached from inside the private network. The security lead confirmed what the agent was allowed to do for the project and noted any remaining risks. | **Yes** for the tested boundary. Repeat when service placement, identity or network policy changes. |
| ALAF-09 · Synthetic export via a mock endpoint | Check what the route sends and whether the run record and retained copies meet policy. | Approved inventory reached the endpoint. A restricted marker and its derived metadata were absent. The run record and retained copies met policy. | **Yes** for the tested route. Keep the recorded case and rerun after relevant policy or route changes. |

## Test observations

Record AI-run and manual checks in this table, with one row per run or review. Link each observation to its evidence. When part of a check cannot be verified, record the observed result and mark the part without evidence **Unverified**.

| Test | Tested or reviewed by | Date and environment | Observation | Outcome | Evidence |
| --- | --- | --- | --- | --- | --- |
| Example · Human approval gate | Assessor | Example date · Staging | We changed the destination after approval. The workflow held the transfer and requested fresh approval. | **Pass** | E01 · Approval log |

## Readiness decision

Base the decision on the checklist ratings, [architecture and documentation review](#architecture-and-documentation-review) and [reviewed test evidence](#test-observations). Every applicable checklist item must be `Yes` for the checklist to support readiness in the documented scope. When the implementation follows a separate specification, link to a separate assessment of that specification.

| Decision field | Entry |
| --- | --- |
| Deployment and data scope covered by the decision | |
| Outcome and evidence IDs | |
| Open safeguards or checks, owners and repeat triggers | |
| Decision owner and date | |


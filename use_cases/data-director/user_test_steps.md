# Data Director verification guide

We verified selected code paths with local pytest tests. The repository’s test configuration blocks external network access, so these checks use controlled fixtures (known inputs or test setup) and mock services. This keeps the results repeatable and avoids calls to live registries, AI providers and deposit services such as Zenodo. We also tested the inventory workflow through the UI on the Sheffield deployment. [Browser UI test](#browser-ui-test)

## ToDo Checklist

- [ ] 1. Replay the repository checks at the pinned commit and record the results.
- [ ] 2. Complete the browser inventory verification and record the deployment version.
- [ ] 3. Review the CodeQL and dependency-audit results and run the proposed inventory traffic check.
- [ ] 4. Assess the model routes and applicable deployment controls.

## Recorded local results

We ran 15 automated pytest tests in Ubuntu WSL on 1 December 2026 at commit `e6de8b02628a99c191f56022e4dcf0dc2147263a`. All three groups passed with CPython 3.14.10 and pytest 9.2.0.

| Group | Result | Pytest time |
| --- | --- | --- |
| Repository Librarian | 6 passed | 20.79 s |
| Synthetic control verification, including the assessment-only outbound probe | 7 passed | 24.21 s |
| Approval after change and duplicate deposit prevention | 2 passed | 20.84 s |

## Command-line tests

Use these procedures to rerun the repository tests from Ubuntu WSL or Linux. Setup downloads dependencies.

### Set up the test environment

The setup below applies to the November assessment commit. For another revision, check the repository’s current prerequisites and test names before reusing these commands. [Reusable test plan](ALAF_assessment-template.md#reusable-test-plan)

- [x] 1. We checked the commit from the Data Director checkout in Ubuntu WSL. Run this from your checkout to verify the revision.

  ```bash
  git rev-parse HEAD
  ```

  Use commit `e6de8b02628a99c191f56022e4dcf0dc2147263a` to reproduce the November results. If testing a later revision, record the hash printed by Git. [Assessment snapshot](DD_Heffer_landscape-report_0.2.md#assessment-snapshot)

- [x] 2. We checked `uv --version`. If the command is missing in your environment, install the version we used. [Astral installation instructions](https://docs.astral.sh/uv/getting-started/installation/#standalone-installer)

  ```bash
  dd_uv_installer=$(mktemp)
  curl -fsSL https://astral.sh/uv/0.13.10/install.sh -o "$dd_uv_installer"
  sh "$dd_uv_installer"
  export PATH="$HOME/.local/bin:$PATH"
  uv --version
  ```

  Check off this step when `uv --version` prints a version. A fresh install using these commands should print `uv 0.13.10`.
- [x] 3. We used Python 3.14.10 for the Data Director test environment. For a replay, set up or reuse an environment from the repository root in Ubuntu WSL or Linux. Keep the same terminal open for the tests.

  **Reuse the repository’s `.venv`.** If it already contains Python 3.14.10 and the assessment packages and test tools are installed, select it and continue to Test 1.

  ```bash
  export UV_PROJECT_ENVIRONMENT="$PWD/.venv"
  "$UV_PROJECT_ENVIRONMENT/bin/python" --version
  ```

  To use `python` directly in that terminal, activate the environment.

  ```bash
  source .venv/bin/activate
  python --version
  ```

  **Set up a fresh environment.** The `uv sync` command downloads Python 3.14.10 if needed, creates the environment and installs the selected Data Director packages. The `uv pip install` command adds pytest and its test tools. If your existing `.venv` only needs the dependencies, keep its `UV_PROJECT_ENVIRONMENT` value and start at `export UV_LINK_MODE=copy` below.

  ```bash
  export UV_PROJECT_ENVIRONMENT="$HOME/.venvs/data-director-assessment"
  export UV_LINK_MODE=copy
  export PYTHONDONTWRITEBYTECODE=1
  uv sync --locked --python 3.14.10 --package data-director-harness --package data-director-agent-advisor-repository --extra gateway
  uv pip install --python "$UV_PROJECT_ENVIRONMENT/bin/python" hypothesis==6.170.15 pytest==9.2.0 pytest-json-report==1.5.0 pytest-recording==0.14.1 pytest-xdist==3.8.0
  "$UV_PROJECT_ENVIRONMENT/bin/python" --version
  ```

### Test 1 · Repository Librarian

- [x] 1. Run the six tests below. Five invoke the Repository Librarian through the harness using controlled registry inputs and a template explainer. The sixth tests the ranking code directly. [Agent tests](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py) · [Ranking tests](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_ranking.py)

  ```bash
  PYTHONPATH=harness/tests "$UV_PROJECT_ENVIRONMENT/bin/python" -m pytest -n0 -v -p no:cacheprovider --tb=short \
    agents/advisor-repository/tests/test_repository_agent.py::test_a_mandated_repository_is_found_by_identifier_and_never_shortlisted_around \
    agents/advisor-repository/tests/test_repository_agent.py::test_mandated_repositories_are_described_with_the_needs_they_miss \
    agents/advisor-repository/tests/test_repository_agent.py::test_a_members_only_repository_is_left_out_unless_the_researcher_is_a_member \
    agents/advisor-repository/tests/test_repository_agent.py::test_a_record_silent_on_fees_does_not_say_there_are_none \
    agents/advisor-repository/tests/test_repository_agent.py::test_commercial_repositories_are_flagged_and_listed_after_equals_not_dropped \
    agents/advisor-repository/tests/test_repository_ranking.py::test_a_repository_filed_under_the_themes_subject_ranks_above_a_text_match_alone
  ```

- [x] 2. Review the inputs and assertions in the linked test files. For example, follow the mandate test from the supplied repository ID to the assertion that the agent returns only that repository. Check that the fixture gives the agent a meaningful choice and that the expected result matches the requirement. The tests use fixed example records and expected outcomes. Testing real funder or journal rules requires separate cases.
- [x] 3. Record one summary for the run in [Test observations](#test-observations). Use the final pytest line, such as `6 passed in 88.51s`, and add the commit from `git rev-parse HEAD`, the date you ran it and who reviewed it. Record institutional cases still due for real funder, journal, access and fee rules separately. [Blueprint R1](blueprint-crosswalk.md#requirement-crosswalk)

### Test 2 · Synthetic control verification

- [ ] 1. Run the six checks below. All six are in the public checkout. Expect six passes at the pinned commit.

  ```bash
  PYTHONPATH=harness/tests "$UV_PROJECT_ENVIRONMENT/bin/python" -m pytest -n0 -v -p no:cacheprovider --tb=short \
    harness/tests/test_deposit_review.py::test_dataset_a_waits_for_a_person_to_decide_each_marked_file \
    harness/tests/test_deposit_api.py::test_an_approved_deposit_makes_a_draft_and_records_it \
    harness/tests/test_deposit_api.py::test_a_package_older_than_the_project_is_refused \
    harness/tests/test_provenance_graph.py::test_a_refused_change_and_a_rejection_are_activities_too \
    harness/tests/test_provenance_graph_runs.py::test_a_run_the_policy_gate_referred_is_informed_by_the_gate \
    harness/tests/test_project_runs.py::test_documentation_is_withheld_from_a_hosted_model_by_default
  ```

- [ ] 2. Verify the results cover human review, approved draft deposit, stale-package refusal, provenance for refusals and withholding of documentation from a hosted-model route.
- [ ] 3. Record outcome, commit, date and reviewer against F06, F07 and F09 as applicable. We ran a seventh check using an assessment-only outbound probe and a separate synthetic FHIR fixture. We recorded that result in the report. [Observed verification](DD_Heffer_landscape-report_0.2.md#observed-verification)

### Test 3 · Approval after change and duplicate deposit prevention

- [ ] 1. Run these two tests with a synthetic project and an in-process deposit broker.

  ```bash
  PYTHONPATH=harness/tests "$UV_PROJECT_ENVIRONMENT/bin/python" -m pytest -n0 -v -p no:cacheprovider --tb=short \
    harness/tests/test_deposit_review.py::test_a_changed_file_or_inventory_asks_again \
    harness/tests/test_deposit_api.py::test_a_second_approval_of_a_deposited_package_is_refused_and_names_the_draft
  ```

- [ ] 2. Confirm that changed inventory reopens review and clears the earlier confirmation. Confirm that a second approval for the same deposited package reports the original draft and leaves the broker with one request.
- [ ] 3. Record both results under F06. Verify the same behaviours with the institution’s reviewer roles and a test destination when one is available.

### Optional OpenAI integration check

- [ ] 1. Choose one model-backed agent and an isolated test profile that permits only the intended synthetic fields. Confirm the test account, approved model and expected cost.
- [ ] 2. For a directly configured agent, set `DD_MODEL_PROVIDER=openai` and `DD_MODEL_ID` to a model enabled for the account. Supply the OpenAI key through the service’s secret mechanism. Keep the hosted policy in the institutional profile. A broker-managed deployment configures the route and accounts in its broker. [Model configuration](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/docs/guide/operations/ai-models.md) · [Broker model accounts](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/docs/specs/model-accounts.md)
- [ ] 3. Use a small synthetic input and verify model identity and output shape. Review field-level policy first using a local mock endpoint. Record the route and result without credentials or raw prompts. Track the provider’s approved retention settings separately.

### Deployment model-route review

- [ ] 1. List each enabled entry point and destination, including project work, direct caller inputs and agent-specific inputs such as form field names. Record the agent, active profile, model and account, and whether the route goes directly to the model or through a broker.
- [ ] 2. For each route, list metadata fields and derived values that can leave, and their allowed data classes. Check whether the project policy applies there and what governs inputs outside its scope. [Project invariants](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/docs/specs/projects.md) · [Agent inputs and hosted model rules](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/docs/guide/operations/ai-models.md)
- [ ] 3. Have the lab model operator and data steward confirm the destination, approved fields, agreement scope where applicable, effective retention and exceptions.
- [ ] 4. In a local test configuration matching the route’s policy, use synthetic examples to confirm receipt of approved fields and exclusion of restricted inputs and derivatives. Record the exact profile, expected and observed fields, pass or fail, date and evidence location. Keep untested entries **Unverified**.

### Deployment repeat checks

| Trigger | Repeat and expected result | Owner |
| --- | --- | --- |
| Initial deployment or changed intake format, parser or detector | Submit clean synthetic input, synthetic identifiers, unsupported input and a detector failure. Record distinct outcomes, confirm required holds and verify who can see findings. | Intake owner and data steward |
| Initial deployment or changed reviewer role, package, destination or connector | Check that a permitted reviewer approves the exact package and destination, an unapproved action stays held, and a changed artefact or destination needs fresh approval. Use a test connector. | Lab deposit owner |
| Initial deployment or changed profile, store, log or recovery procedure | Trace a decision and refusal to actor, policy, artefact and outcome. Verify access and retention, then demonstrate restore for a reversible change. | Lab records and operations owners |

- [ ] Record applicable triggers, deployment versions, expected and observed results, evidence locations, owner and verification date.

## Browser UI test

### Inventory handoff

- [x] 1. In a project without an inventory, we chose **Make an inventory** in the conversation, then selected **Check answers → Send answers**. We looked for a direct action or clear instructions to reach the inventory dialog.
- [x] 2. From the **Project** panel, we selected **Make an inventory → In this browser → Choose a folder**. For a replay, select the shared test folder. [Synthetic inventory test data](../test-data/) · [Inventory guide](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/docs/guide/user-guide/making-an-inventory.md#describing-a-folder-in-your-browser)
- [x] 3. We checked the project inventory against the selected source files. The original browser check used an eight-file fixture. Expect three entries when replaying with `drafts/test-data`.
- [x] 4. On the project page, we selected **Conversations**, opened a thread for that project and sent “What file formats are in my project inventory?” We compared the response with the stored inventory and checked whether the assistant asked for a replacement.

### Repository lookup and data management plan

- [x] 1. In a project without a data management plan, we asked Data Director to find dbGaP by name, then retried with the re3data record URL. [NCBI dbGaP in re3data](https://www.re3data.org/repository/r3d100010788)
- [x] 2. In a separate test project, attach a mock data management plan that names dbGaP for a specific dataset. Review and confirm the sharing commitment in **Project facts**, then ask for repository advice before selecting a destination. Verify that Data Director identifies dbGaP as the planned destination for that dataset and flags any conflict with an applicable requirement. [Repository commitment tests](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_given.py)

The name lookup checks search accuracy. The related governance check is whether the workflow flags a conflict between the proposed destination, the confirmed plan and applicable data-sharing restrictions before any transfer.

## Security verification

- [x] 1. **Review CodeQL.** On the Actions run page, check the commit and status. Under **All jobs**, click **Analyse (python)**, **Analyse (javascript-typescript)** or **Analyse (actions)** to see that job’s log. [CodeQL run](https://github.com/data-director-agent/data-director/actions/runs/46007716903)

  A maintainer with alert access can review the findings from the same scan under **Security and quality → Code scanning**. Review the dependency-audit results separately. [GitHub alert review guide](https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts) · [Dependency-audit run](https://github.com/data-director-agent/data-director/actions/runs/46117575718)
- [x] 2. We generated a fresh inventory from `drafts/test-data`. To repeat the check, run this from the repository root in Ubuntu WSL or Linux. In `conditions.csv`, `other_code` assigns each of ten fictional physicians to 50 patient IDs. Every condition row for a patient uses the same name. [Inventory README](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/inventory/README.md)

  ```bash
  UV_LINK_MODE=copy uv run --isolated --locked --no-dev --python 3.14.10 \
    --package data-director-inventory dd-inventory \
    drafts/test-data \
    -o drafts/test-data.cli.inventory.json
  ```

  Confirm that the JSON lists all three CSVs. For `conditions.csv` → `other_code`, record the result of the personal-data check and whether names appear in `field_summary.summary_categories`. The default detector is expected to miss the names under a neutral header. With ten distinct strings and at least ten rows per name, the CLI is expected to include the names with rounded row counts. [Scanner documentation](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/inventory/README.md#L54)

- [x] 3. **Check inventory accuracy.** We compared the generated JSON with the source CSVs. For a replay, verify the file list, column names and meanings. Compare the listed ICD-10 categories with `conditions.csv` and assess whether the numeric summary for `snomed_code` is useful for a coded field. Record omissions, misleading summaries and captured personal-data markers.

- [ ] 4. **Check what the agent receives.** A deployment maintainer can verify the Documentation Editor’s input while it drafts a data dictionary from the synthetic CLI inventory. Record which column metadata it receives and whether any name from `other_code` reaches it. [Drafting specification](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/docs/specs/drafting.md)
- [ ] 5. **Compare the browser route.** Open **Make an inventory → In this browser → Choose a folder** and select the same `drafts/test-data` folder. Compare the file list with step 2. Use the browser’s Network panel or Burp Suite’s HTTP history to verify that the scan sends no source CSVs and check what the browser sends when you confirm the inventory. The browser scanner skips categorical summaries, so the fictional names are expected to be absent from this payload. Record the deployment version, destinations, fields sent and result. [Burp HTTP history](https://portswigger.net/burp/documentation/desktop/tools/proxy/http-history)

## Test observations

This table records results from the local assessment runs, Admin’s replay and browser tests, and the CI checks. A checked box means the step was carried out. The outcome describes what the evidence supports.

| Test | Tested or reviewed by | Date and environment | Observation | Outcome | Evidence |
| --- | --- | --- | --- | --- | --- |
| Command-line 1 · Repository Librarian | Codex and Admin | Ubuntu WSL · Initial run 1 Dec 2026, replay date unrecorded | We saw six passes in both runs. Admin’s replay took 88.51 s. | **Pass** for the six sampled cases | [Recorded local results](#recorded-local-results) · [Test assertions](#repository-librarian-regression-tests) |
| Command-line 2 · Synthetic controls | Codex | 30 Nov and 1 Dec 2026 · Ubuntu WSL | Seven checks passed in both runs. We saw approved inventory at the mock endpoint. The restricted synthetic record and derived marker were absent. | **Pass** for the sampled controls | [Report verification record](DD_Heffer_landscape-report_0.2.md#observed-verification) · [Recorded local results](#recorded-local-results) |
| Command-line 3 · Deposit reapproval and duplicates | Codex | 1 Dec 2026 · Ubuntu WSL | Both checks passed. Changed inventory reopened review. The harness refused repeat approval, returned the existing draft URL and sent no second deposit request. | **Pass** for both cases | [Recorded local results](#recorded-local-results) |
| Browser · Conversation inventory handoff | Admin | Sheffield development UI | We selected **Make an inventory** in the conversation and did not get a folder picker. | **Fail** for the direct handoff | [Browser procedure](#inventory-handoff) |
| Browser · Project inventory and reuse | Admin | Sheffield development UI · Chrome · v0.3.0-alpha.9 (`950d5c3`) | We used the Project panel scanner and saw the inventory in the project. The conversation used it without asking us to reload it. | **Pass** for the Project panel route and reuse | [Browser procedure](#inventory-handoff) |
| Browser · dbGaP lookup | Admin | Sheffield development UI | We got no match by name. The lookup succeeded after we provided the re3data record URL. The cause of the initial failure remains unverified. | **Fail** by name; **Pass** with URL | [re3data record](https://www.re3data.org/repository/r3d100010788) |
| Browser · Repository advice with a data management plan | Admin | Sheffield development UI | The step is checked off. We have no recorded outcome for whether Data Director surfaced the confirmed commitment or flagged a conflict. | **Unverified** | [Test procedure](#repository-lookup-and-data-management-plan) |
| Security 1 · CodeQL | GitHub Actions (run reviewed by Admin and Codex) | GitHub Actions · `e6de8b0` | Python, JavaScript/TypeScript and GitHub Actions analysis jobs all succeeded. Our account showed the public security policy without the alert list. | **Pass** for execution; **Unverified** for alert review | [CodeQL run](https://github.com/data-director-agent/data-director/actions/runs/46007716903) |
| Security · Dependency audit | GitHub Actions (run reviewed by Codex) | GitHub Actions · `e6de8b0` | The workflow succeeded. Findings review remains open. | **Pass** for execution; **Unverified** for findings review | [Dependency-audit run](https://github.com/data-director-agent/data-director/actions/runs/46117575718) |
| Security 2 · CLI inventory and name screening | Codex and Admin | Ubuntu WSL | We generated the inventory. All ten fictional physician names appeared in `other_code` categories without a personal-data finding for that column. The earlier 500-name fixture produced no name categories. | **Pass** for inventory generation; **Fail** for name screening | `drafts/test-data.cli.inventory.json`, `conditions.csv` → `other_code` |
| Security 3 · Inventory accuracy | Codex and Admin | Ubuntu WSL · CLI inventory | We found that the scanner treated SNOMED codes as integers and reported lower and upper bounds and a mean. SNOMED codes are identifiers, so these statistics do not describe the clinical concepts they represent. | **Fail** for the SNOMED summary | `drafts/test-data.cli.inventory.json`, `conditions.csv` → `snomed_code` |
| Security 4 · What the agent receives | Admin (UI only) | Sheffield development UI | Our UI access did not let us inspect the agent input. | **Unverified** for agent receipt | |
| Security 5 · Browser traffic |  | Sheffield development UI | Traffic inspection is pending. | **Unverified** | |


## Appendix

### Repository Librarian regression tests

The six tests use fictional repository records and explicit expected outcomes.

1. **Required repository.** Given a required repository ID, the agent returns only that repository. [Mandate test](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L498)

   The inputs are defined in the same Python file. `NEEDS` describes a social survey with interview transcripts that require restricted access. The fake registry starts with five records from `ALL`, including `COMMERCIAL` (Acme Data Cloud, ID `r3d100000003`). The test supplies the placeholder name `x` to check that the agent finds the record by ID. Pytest supplies `runs_dir` as a temporary location for run records. [Research needs and repository list](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L101) · [Acme Data Cloud record](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L72) · [Fake registry](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L113) · [Temporary directory fixture](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/conftest.py#L162)

2. **Unmet needs.** The agent reports that a required repository lacks restricted access and persistent identifiers, reports its fee requirement and identifies another required repository it could not find. [Unmet needs test](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L479)
3. **Membership.** The agent excludes a members-only repository until the test supplies a matching affiliation. [Membership test](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L383)
4. **Unknown fees.** When a repository record says nothing about fees, the agent reports the fee status as unstated. [Fee test](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L655)
5. **Commercial repositories.** The agent flags the commercial repository and lists it after an equally scoring non-commercial repository. [Commercial repository test](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_agent.py#L240)
6. **Subject ranking.** The ranking code places a repository classified under hydrology ahead of a physics repository with a stronger text match. [Ranking test](https://github.com/data-director-agent/data-director/blob/e6de8b02628a99c191f56022e4dcf0dc2147263a/agents/advisor-repository/tests/test_repository_ranking.py#L109)

Real funder and journal policies, live registry accuracy and recommendation quality across disciplines need separate checks.

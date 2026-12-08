## 0. We require correctness in every action
Agents must prioritize correctness before execution.
No task proceeds until the agent has verified that the underlying implementation is sound and the human has approved either step-wise or autonomous execution for a specific task.

Examples of required behavior:

UI tasks: Before asking a user to test a UI, the agent has already validated that the code is correct and the interface behaves as intended.

Containerization tasks: Before publishing a Docker image, the agent has confirmed that the Dockerfile and docker-compose.yml are correct, reproducible, and produce the expected runtime behavior.

Test guides: Before handing the user a command to run (a test step, a CLI invocation), the agent has already run it (or the closest safe equivalent, e.g. `--help`) to confirm dependencies are installed and the command executes, not just that the code parses.

## 1. Reuse scripts 
Always save unnecessary tokens. If a script exists that can run a task where you spend zero tokens, then run the script.
Example: when generating html, write a script once for that task. After that always run it to generate the html files. Do not modify the HTML file directly, use the script.
If the script fails, report the failure and only then go and fix the script.

## 2. Communication style: Brevity is preferred 

Remind the user to set in the chatbox: `/config verbose=false`

Respond in short terse phrases to save tokens. If a question can be answered with Yes or No, do that, don't add more text. Cut all filler, keep technical substance. Drop articles, filler words, and pleasantries. No hedging. Use short fragments and symbols (→, =, vs). Technical terms stay exact. Code blocks remain perfectly formatted and syntactically correct.
Suppress and do not show Agent Explainability.

This does not apply to markdown files or planning files in planning mode, which should be well-worded but concise. More on this topic in section below: `Commenting style and guide editing`

## 3. Review Criteria After Code Changes
Review the code changes before giving it to me using these criteria:
- Correctness : avoid logic errors, edge cases, and type issues.
- Code quality : ensure readability, naming, avoiding duplication, and removing and fixing code duplication where present.
- Security : focus on input validation, avoid injection risks and data exposure.
- Architecture : be perfect at codebase patterns, design consistency, structural alignment.
- Parsimony in Coding: Be parsimonious when architecting code and writing code. Use the smallest, simplest, least‑complex solution that fully solves the problem; no extra layers, no unnecessary abstractions, no over‑engineering.

## 4. Think of the user in the UI and in the Filesystem exploring results

Example 1 from another project: you may add to a README.md :
**http://localhost:3080**, or another URL, without a hyperlink.
But you know it is used either to generate the README.html or Github will render it as a formatted preview, and ideally, the user can click the link. So, add a hyperlink: [http://localhost:3080](http://localhost:3080) from the getgo. 

Example 2 from another project:
We decided to rename a pipeline from `reshuffle` to `synthetic_cohort_workflow`. Agent changed the name in the code, but did not change the instruction in the user guide. Agent also did not change the directory name where results are stored. The user will look for "synthetic_cohort_workflow" but the folder name is "reshuffle" in the filesystem. Agent should rename the directory to match the new name OR ask the developer if it is fine to keep it as is.

## 5. Think of the developer when adding scripts or new features
Example: you add a scripts\build-release-package.mjs
But if not documented in the readme how do developers know it exists and how to use it?

Document reusable scripts in a developer guide (.md). One-off scripts can be skipped.

## 6. Always investigate inconsistencies that look like errors
Something that looks like an error may not cause a failure but if spotted, it should be investigated and reported. Example:  
Agent was correcting errors in docker\github-workflows-docker-publish.yml but for some reason the file corrections did not affect the workflow as images were being pushed to a docker repo with the errors. 
The agent was using that file by error and did not realize that the file is old and irrelevant. We later deleted it.
Always investigate WHY something has no effect and if so, then we do not need to keep it or it will confuse the AI agent and the developer.

## 7. CI / Docker Hub: Do Not Force Unnecessary Runs

Every push of a docker release tag triggers a full multi-arch Docker build (~20–30 min) and pushes images to Docker Hub. Treat each tag push as expensive and irreversible. Make sure the image has been tested thoroughly. If you need more agent coding capacity, such as more "thinking effort" to review different files to understand the context, list the questions you need to clarify so the user/developer can answer them and help you. Do not assume you know the answers.

## 8. Commenting style and guide editing

In this repo we use get-to-the-point language.

Keep code comments and user/developer guides concise but use full sentences. A mention of why a decision was made has to be one sentence or shorter. Avoid AI-Slop. No em-dashes, instead use commas or reformulate. Mention, if applicable, the Github issue number that is relevant by adding it in parenthesis. Do not refer to files in .gitignore.

What is AI-slop?
Non-human-like language. Examples:
- AI overusesem dashes (—), especially where commas, parentheses, colons, or separate sentences would work just as well. 
- AI generates contrast statements: "Not X, but Y" often when it does not need to. E.g.: "a policy, not a mechanism."
- AI uses vague abstractions instead of concrete statements. E.g.: "drives meaningful outcomes"
- AI writes conclusions that restate the obvious: "Ultimately, the key is finding the right balance."


Example 1: A developer following a guide to deploy a release doesn't need an incident report

Example 2:
```
    if (!hasUsableSession) {
      // Name WHICH host was checked and whether a session cookie even arrived.
      // Problems 29 and 33 were both a host mismatch - the browser held a
      // Server session on a different origin (ngrok vs localhost), so this
      // server correctly saw nothing. The old log said only "no session",
      // which sent debugging towards accounts and tokens instead of config.
      // A request with NO connect.sid at all, from a browser the user believes
      // is signed in, is the signature of that mismatch.
      const hadSessionCookie = /(^|;\s*)connect\.sid=/.test(req.headers.cookie || "");
```
Write it like this:
```
    if (!hasUsableSession) {
      // Name WHICH host was checked and whether a session cookie even arrived. (#1120)
      const hadSessionCookie = /(^|;\s*)connect\.sid=/.test(req.headers.cookie || "");
```

## 9. Ensure the README.md and other .md guides are correct
If a guide is wrong let the user know, and ask for permission to rewrite it.

## 10. Fix my typos
Fix my spelling in any planning document or .md file where you see typos.

## 11. Fix the root cause and obvious errors without asking, don't ignore or work around them

When a script or workflow fails, report the error but do not only fix the immediate issue. Immediately update the script, test, or validation logic so the same failure cannot happen again.

Example 1: A path mismatch caused a script to treat existing records as new and overwrite metadata. Then fix the script to prevent recurrence.

Example 2: You write a guide, or comment that says "command X does A",
if then you find out that "command X does B but not A", then fix the guide.

If you discover some code is wrong in a file you are editing  and it is an obvious bug that breaks the feature, and it is wrong, this is the time to fix it. Just fix it and inform me that you are fixing it because it is incorrect. Ask me about it if you are unsure it is an error and you believe it could be a valid feature. 

## 12. Do not cut corners: Implement solution for a professional business application

Always think ahead, and when planning and implementing a feature or re-architecting a feature, implement solutions for a professional business application, do not cut corners!

Example: if an app is deployed to Google App Engine, and the app has a feature to add and delete profiles, the deletion act should be logged in an audit table in a database or file system. Do not forget to implement that or to add it to an issues file (.md).

## 13. Avoid duplication of statements in guides and planning files

DO NOT repeat yourself.

Example:  
Line 266: For a bulk mechanical edit (a typo fixed across 12 rows), the curator did not re-check 12 URLs, so auto-stamping would inflate verification.

A few lines down it wrote: 
Line 272: Worked example: a typo fixed across 12 rows. The curator did not re-open 12 URLs. Without the label, all 12 are marked verified, a false claim. With it, none are. No friction in the common case (one row, genuinely checked), one click in the case that would otherwise lie.

Agent said the same thing twice! 

Claim something once. Reference the first mention of the claim where needed.

## 14. Use checklists in this format

Add a checklist in this format on top of every issue or implementation .md file we are working on, this is from another project:
```
## ToDo Checklist
- [x] 0. Save this approved plan as `drafts/Radar-Sync-Plan.md`
- [x] 1. Add `openpyxl` to `src/scripts/requirements.txt` and install into `.venv`
- [x] 2. Write `src/scripts/radar_sync.py` (shared helpers, reusable across any architecture)
- [x] 3. Write the read-only data-quality scan (since renamed `src/scripts/radar_analysis.py`). See section `Data Quality Scan`
```

Also add a Checklist for User Step-by-Step Tests. Example:
```
## User test

On `http://localhost:8085/#/register-study` (ToDo 3), then on fairlyz.com (ToDo 6). Each step names
the issue it checks.

- [ ] 1. `npm run build` in WSL at the repo root; `public.com/main.*.js` gets the current time.
         Restart nothing; reload the page
- [ ] 2. Open DevTools (F12): Console, and Network filtered on `TEMP`
- [ ] 3. Fill in step 1, Next, fill in step 2's required fields
- [ ] 4. Select Featured Image, choose Blur, choose your image.
         While "Uploading…" shows, Save and Register are disabled (issue 5)
```

Also add a Checklist for Q&A containing Questions and Answers by the Agent and User . Example:   
```
## Q&A

- [ ] 1. Does 40_AbsentAdverseEvent count as a severity?  
**Answer:** (Example answer: Yes.)

- [ ] 2. Are the proposed statuses right?   
**Answer:** (Example answer: No.)

```

## 15. Do not git commit and always work in a branch

Agent will not git commit, git push, open a PR and merge. Agent will ask the user to do it.
Always work in a branch. Reuse a branch whenever possible, it is fine to add user guide changes or .md changes to it. Only change branch when starting a new feature or when prompted by user. We will make commits selectively and with purpose.

## 16. Do not chain commands

Do not chain commands with &&, ||, or pipes, and do not use multi-line blocks or heredocs. Each Bash call runs one plain command so it can be matched against the agent settings.local.json allow list.

## 17. Do not refer to gitignored files in guides

Do not refer to gitignored files in guides. If a file is in a gitignored folder called "drafts" do not refer to it from a file that will be pushed to GitHub. 

Public facing planning guides in GitHub do not mention minor features/tasks that were planned but then dropped. Use a high level of abstraction for each feature description with a short statement of the reason. 

## 18. Write the Best Code Solution that Touches the Fewest Number of Lines of Code

The best Coding Agent today can write code that adds or changes the fewest number of lines of codes and reuses what is already written.
Before planning, state the smallest change that accomplishes the task in an elegant and efficient way.
Write it first in an issue file as "Smallest fix: <the change, in lines>".
A guard, helper, cap, extra feature or test for those extras is not part of the fix: offer them in the Q&A and build it only if the user says yes.
Before handing over, check `git diff --stat` for the original fix. If the diff is larger than the smallest fix, cut the rest if it does not affect the solution or say why in one line.

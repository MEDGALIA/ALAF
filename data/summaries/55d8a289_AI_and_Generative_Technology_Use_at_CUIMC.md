---
id: 55d8a289
resource_name: AI and Generative Technology Use at CUIMC
url: https://www.it.cuimc.columbia.edu/ai-and-generative-technology-use-cuimc
summarized_date: 2026-12-01
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## AI Tools x Data Classification matrix

Columbia University Irving Medical Center publishes public AI-use guidance for staff, faculty and
researchers. Its core artifact is an AI Tools x Data Classification matrix: for each approved tool
(Columbia ChatGPT Education, Microsoft Copilot, the CU AI Toolkit on OpenAI, AWS Bedrock), the page
states which data classification, including Sensitive Data such as PHI, that tool may take. It
names one explicit exclusion inside an otherwise-approved tool: the OpenAI API's live web search
feature is not approved for Sensitive Data. Research use of AI on sensitive data is routed through
the institution's existing IRB process to CUIMC's AI governance committee for review, rather than
left to the individual researcher's judgment. The page also flags a model-level compliance gap
inside an approved service: on AWS Bedrock, Claude Fable 5 and Claude Mythos 5 are named as not
HIPAA compliant, so tool approval does not uniformly cover every model behind it.

## Comparison with other institutions

Compared with the two other institutional AI policies reviewed alongside this one, Columbia's is
the most procedurally complete for a research setting: [Stanford School of
Medicine's](https://med.stanford.edu/md/mdhandbook/section-3-md-requirements-procedures/3-32--generative-artificial-intelligence--ai--policy.html)
policy states the same "no PHI in public tools" rule and names approved internal alternatives, but
defines no data-classification matrix and no IRB routing step. [OHSU's GME
48](https://www.ohsu.edu/sites/default/files/2026-02/gme-48-ai-use-in-gme.pdf) adds a formal
AI Governance Committee and an approved/prohibited tools registry, closer to Columbia's structure,
but it is scoped to graduate medical education rather than the whole institution and also stops
short of a published data-classification matrix or an IRB handoff. Columbia is the only one of the
three that publishes both pieces together: which data class may go to which tool, and where
research use gets routed for review.

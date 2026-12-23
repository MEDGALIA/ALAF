---
id: 5693fd9a
resource_name: Mistral AI Zero Data Retention
url: https://help.mistral.ai/en/articles/347612-can-i-activate-zero-data-retention-zdr
summarized_date: 2026-12-10
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## Zero Data Retention excludes agents, explicitly

Mistral AI's help documentation describes Zero Data Retention (ZDR), the EU-hosted counterpart to
the retention question OpenAI's enterprise privacy page answers for US-hosted inference. Mistral states
that it replicates data across multiple EU zones, and that standard API use retains input and
output for 30 rolling days for abuse monitoring unless ZDR applies. ZDR has limits: it is available only to pay-as-you-go accounts, only on stateless endpoints (chat
completions, FIM completions, embeddings, moderation and classification endpoints, OCR, audio
speech and transcription), and only after Mistral approves a request that states a legitimate
reason. Mistral's documentation draws an explicit line: ZDR does not apply to
stateful products, naming the Agents API itself among the exclusions, alongside batch files,
conversations, libraries, and Chat.

## Based on EU Regulations

France's Ministry of the Armed Forces awarded
Mistral a framework agreement to deploy its models across the military, and France and Germany
have signed a joint agreement to use Mistral for public administration, part of a broader
"sovereign AI" push that has begun excluding US providers from some public-sector contracts.
Mistral's Data Processing Addendum defines the GDPR as part of its
"Applicable Data Protection Law," commits to complying with it, and uses GDPR-required Standard
Contractual Clauses for international data transfers.

## Why this is in scope

It maps to Model Routing and Data Retention. Mistral states which of its own agentic products ZDR
does not cover: agent traffic routed through the stateful Agents API cannot use ZDR, regardless of
account type or request approval.

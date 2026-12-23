---
id: 7d74fbfe
resource_name: Open WebUI Chat Data Privacy and Encryption
url: https://docs.openwebui.com/security/chat-data-privacy-and-encryption
summarized_date: 2026-12-22
summarized_by: Claude Sonnet 5.5
reviewed_by: "@pbuendia"
---

## Encryption at rest and admin access are left to the deployment

Open WebUI is a self-hosted chat front end that runs entirely offline and connects to Ollama, vLLM and other OpenAI-compatible servers, but also to cloud providers such as OpenAI and Anthropic. Its own privacy page states that chat titles are stored as plain text and chat content as plain JSON in the database, uploaded files are unencrypted, and document chunks are plain text in the vector store. Protection at rest has to come from the database or volume (PostgreSQL with encrypted volumes, TLS and encrypted backups). `WEBUI_SECRET_KEY` protects sessions, not chat data.

The page says to "treat every admin as able to read every chat". The settings `ENABLE_ADMIN_CHAT_ACCESS=false` and `ENABLE_ADMIN_EXPORT=false` only hide chats in the interface. Admins can still reach the data through server-side tools, internal sub-agent chats, or database and backup access.

## Cloud connections are the way around the local model

Prompts and context sent for inference may be visible to any external provider an admin has configured. The page advises approving providers by data class, restricting external models by group, and using private or local endpoints for data that must stay inside the institution. Temporary Chat avoids saved history but does not stop prompts reaching the model, and tools may still store data. File uploads, knowledge access, workspace tools, community sharing and API keys should be off unless an approved group needs them. For HR, legal or regulated work it recommends a separate instance with its own database, operators and credentials, and for general use it recommends SSO and MFA.

## How the three self-hosted resources fit together

Ollama (`61289c89`) serves models on a single workstation. vLLM (`b99a855c`) serves them to a team from a VPC or on-premises cluster. Open WebUI is the interface that sits in front of either one, and it adds the user accounts, chat history and optional retrieval. Each has its own failure mode: an exposed Ollama or vLLM port, and an Open WebUI instance with a cloud provider connected.

## Why this is in scope

Cloud connections map to Model Routing and Data Retention, and the admin visibility, SSO and MFA guidance to Service Identity and Delegated Access. An assessor can use the page to ask which providers are connected, who can read chats, and where the database is encrypted.

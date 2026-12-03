---
id: b39dc1d1
resource_name: OpenAI Responses API Migration Guide
url: https://developers.openai.com/api/docs/guides/migrate-to-responses
summarized_date: 2026-12-02
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## An agentic loop by default

This OpenAI guide covers migrating off the legacy Chat Completions and Assistants APIs to the
Responses API. The new API ships an agentic loop by default, with built-in tools the legacy API never had:
web search, file search, computer use, code interpreter, and remote MCP. `store: true` keeps state
turn-to-turn, preserving reasoning and tool context across a conversation without the caller
resending it each time.

## A stateless path for Zero Data Retention

Organizations with Zero Data Retention (ZDR) requirements cannot use the stateful mode, since
retaining reasoning and tool context across turns conflicts with their compliance or data-retention
policy. For these cases OpenAI offers encrypted reasoning items: with `store: false`, each response
still returns `encrypted_content`, which the caller must preserve and replay on the next turn to
keep the benefit of prior reasoning without the server storing anything. For ZDR organizations
specifically, OpenAI enforces `store: false` automatically; `encrypted_content` is decrypted only in
memory to generate the next response, then securely discarded.

## Why this is in scope

A team migrating from the legacy API inherits a different default: `store: true` is not the old
API's stateless-per-call behavior, so the migration itself needs the ALAF Model Routing and Data
Retention item re-verified rather than assumed carried over. The new tools (computer use, remote
MCP) also expand what the API can reach, so an access-control review written for the legacy API
does not automatically cover them.

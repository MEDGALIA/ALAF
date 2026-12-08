---
id: dbe3741e
resource_name: LangChain Agents Overview
url: https://docs.langchain.com/oss/python/langchain/overview
summarized_date: 2026-12-08
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## Agent = Model + Harness

LangChain's current overview of building agents centers on an agent that is a model
plus a harness, with the surrounding code managing the model's inputs, outputs, and tool calls.
LangChain provides `create_agent`, a minimal, configurable harness over a unified interface across
model providers (OpenAI, Anthropic, Google, and others), with working code examples across nine of
them. The page compares `create_agent` to LangChain's other offerings, pointing to Managed Deep
Agents for a more complete, ready-made harness and to LangGraph for workflows that combine
deterministic and agentic steps.

## Why this is in scope

This is the baseline reference for what defining and implementing an agent looks like in practice;
the ALAF checklist items assume a reader already has this background. It carries no compliance
content and no checklist mapping of its own; it is included here as reference material for readers
who need the underlying concept explained.

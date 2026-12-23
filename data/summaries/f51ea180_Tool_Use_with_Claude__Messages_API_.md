---
id: f51ea180
resource_name: Tool Use with Claude (Messages API)
url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
summarized_date: 2026-12-23
summarized_by: Claude Opus 5.5
reviewed_by: "@pbuendia"
---

## Where a tool call runs

Anthropic's documentation describes tool use, also called function calling, as Claude returning a structured call that either the developer's application runs or Anthropic runs. The page states that tools "differ primarily by where the code runs." Client tools, which include user-defined tools and tools with Anthropic-defined schemas such as `bash`, `text_editor`, memory, computer use and browser use, run in the developer's application: Claude returns a `tool_use` block, and the application runs the operation and sends back a `tool_result`. Server tools, such as `web_search`, `web_fetch`, `code_execution`, `tool_search` and the MCP connector, "run on Anthropic's infrastructure" with no handler code in the application. The code execution tool runs Python and Bash in a sandboxed container.

## When Claude calls a tool

With the default `tool_choice` of `auto`, Claude decides on each turn whether to call a tool, based on the request and the tool's description. The system prompt can steer this, and `tool_choice` can require a tool call. Adding `strict: true` to a tool definition makes Claude's tool calls follow the tool's schema. The page states that when a required parameter is missing, Claude Opus is more likely to ask for it, while Claude Sonnet may infer a value, and that "this behavior is not guaranteed."

## Pricing

Tool use is priced on input and output tokens, including tool definitions and `tool_use` and `tool_result` blocks. Some server tools, such as web search and code execution, add usage-based charges.

## Why this is in scope

The client and server tool split determines whether data passed to a tool stays in the developer's application or is processed on Anthropic's infrastructure, which maps to Model Routing and Data Retention and to Outbound Data Controls.

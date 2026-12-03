---
id: 022e4e1c
resource_name: VS Code Agent Trust and Safety
url: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety
summarized_date: 2026-12-02
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## Layered controls, not one switch

Microsoft's documentation for what limits a VS Code agent, and separately, what it does with the
results. Agent sandboxing uses OS-level isolation to restrict what terminal commands running inside
it can reach on the host machine. Making a tool available to the agent and approving a specific use
of that tool are kept as two separate decisions, with Manual permissions letting runtime rules and
saved approvals govern which tool calls proceed without a fresh prompt each time. Sensitive-file
approval adds a review step before edits to designated files, on top of the general diff review
agents already produce.

## Trust does not transfer between boundaries

A sandbox is not a guarantee that no data leaves the machine: permitted network access and any
tools that run outside the sandbox carry their own, separate controls. The documentation is explicit
that trust is decided independently for workspaces, extensions, MCP servers, and network
destinations, so trusting a workspace does not imply trusting whatever network destination a tool
inside it tries to reach. Stored session history and agent memory can also persist beyond the
current request; where that data lives and who can read it back depends on the harness, service,
and configuration in use, not on a single setting.

## Why this is in scope

This page is relevant specifically where a VS Code agent reaches research data through the editor's
own tooling, not because of IDE features generally. The parts that matter for ALAF are the
human-approval gate on tool use and sensitive files, and the separate trust decision for outbound
network destinations, since both bound what the agent can do with data it has already been given
access to.

---
id: abbd844c
resource_name: MCP Security Best Practices
url: https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices
summarized_date: 2026-12-02
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## Validate every token; never forward one unchecked

The Model Context Protocol security guide defines required implementation practices, each designed to prevent a specific attack. An MCP server must reject any token not issued specifically for that server and must validate a client's token before forwarding requests to downstream APIs. Failing to perform these checks enables confused-deputy attacks, where a proxy server's static client ID allows an attacker to bypass user consent and obtain an authorization code.

## Block risky destinations; gate local execution on consent

Clients must block private and reserved IP ranges and enforce HTTPS when following OAuth discovery URLs, because a malicious MCP server could otherwise redirect them to internal services or cloud metadata endpoints through SSRF attacks. An MCP implementation requires an explicit consent dialog showing the exact command before a local server runs, because local MCP servers execute with the same privileges as the client that starts them. It must also sandbox local execution, treat a state handle as insufficient for authentication on its own, and apply least-privilege access by granting only the permissions initially required and expanding them incrementally when needed.

## Why this is in scope

This single page maps onto three ALAF checklist items at once: service identity and delegated
access (confused deputy, token passthrough), outbound data controls (SSRF mitigations), and the
human approval gate (local server consent before execution). It is the closest thing in the
Knowledgebase to a dedicated MCP threat model, as opposed to a vendor's "what is MCP" overview.

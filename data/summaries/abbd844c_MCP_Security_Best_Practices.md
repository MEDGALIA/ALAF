---
id: abbd844c
resource_name: MCP Security Best Practices
url: https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices
summarized_date: 2026-12-02
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## Confused deputy and token passthrough

The Model Context Protocol's own security guide, covering attack vectors and required mitigations
for MCP implementations. Confused deputy attacks exploit an MCP proxy server that uses a static
client ID with a third-party authorization server, letting an attacker skip user consent and steal
an authorization code. Token passthrough is a related, explicitly forbidden anti-pattern: an MCP
server must not accept tokens that were not issued specifically for it, and must not forward a
client's token unvalidated to a downstream API, since doing so breaks the downstream service's trust
boundary and audit trail.

## Network and local-execution risks

Server-Side Request Forgery (SSRF) is a named risk during OAuth discovery: a malicious MCP server
can point a client at internal services or cloud metadata endpoints unless the client blocks
private/reserved IP ranges and enforces HTTPS. Local MCP servers carry their own risk, since they
run with the same privileges as the client that launched them; the guide requires an explicit
consent dialog showing the exact command before a locally configured server runs, plus sandboxed
execution with minimal privileges. The guide also covers state-handle hijacking (never treat
possession of a handle as authentication) and scope minimization (grant the least privilege needed,
elevate incrementally, rather than requesting broad scopes upfront).

## Why this is in scope

This single page maps onto three ALAF checklist items at once: service identity and delegated
access (confused deputy, token passthrough), outbound data controls (SSRF mitigations), and the
human approval gate (local server consent before execution). It is the closest thing in the
Knowledgebase to a dedicated MCP threat model, as opposed to a vendor's "what is MCP" overview.

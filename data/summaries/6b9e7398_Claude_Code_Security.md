---
id: 6b9e7398
resource_name: Claude Code Security
url: https://code.claude.com/docs/en/security
summarized_date: 2026-12-23
summarized_by: Claude Opus 5.5
reviewed_by: "@pbuendia"
---

## Auto mode is the default starting mode

Anthropic's security page for Claude Code says a session's permission mode sets which actions the agent can take without asking first. Auto mode is the built-in starting mode for interactive terminal and VS Code sessions: a separate classifier model reviews actions instead of the user and blocks the ones it judges unsafe. Explicit ask and deny rules still apply, and an organization can turn auto mode off. In Manual mode, the agent starts with read-only permissions and asks before it edits files, runs tests or executes commands, except for a built-in set of read-only commands such as `ls`, `cat` and `git status`. Accept Edits mode approves file edits and a fixed set of filesystem commands, such as `mkdir`, `rm`, `mv` and `sed`, for paths in the working directory. The page states: "You're responsible for reviewing proposed code and commands for safety before approval."

## The working directory boundary is a prompt, not a sandbox

In Manual mode, Claude Code asks before its file tools read or write outside the folder where it was started. The page states that the boundary "is a permission prompt, so a Bash command you approve can still write anywhere your user account can." Restriction at the operating system level comes from the optional sandbox, which isolates Bash commands by filesystem and network. In Manual mode, network commands such as `curl` and `wget` prompt by default. A deny rule matches the command as written, and the sandbox's network isolation does not depend on the command text. On Windows, the page warns that WebDAV may let Claude Code send network requests that bypass the permission system.

## Trust, MCP servers and credentials

An interactive session shows a workspace trust dialog in an untrusted folder, and servers in a project's `.mcp.json` have their own approval prompt. A non-interactive `-p` session shows neither prompt. Anthropic reviews connectors against listing criteria before adding them to its directory, but "does not security-audit or manage any MCP server." API keys and tokens are stored in the macOS Keychain when available, in a file with mode `0600` on Linux, and in a file under the user profile directory on Windows.

## Cloud sessions

Cloud sessions run commands in an isolated, Anthropic-managed VM by default, with network access limited by default and configurable. GitHub credentials stay encrypted on Anthropic's servers and never enter the VM, which holds a short-lived credential scoped to the session. A GitHub proxy rejects branch deletions and pushes other than branches, and cloud operations are logged for audit. In a self-hosted environment, isolation, network egress and git credentials are the deployment's responsibility. Remote Control sessions run locally, and the session transcript is stored on Anthropic servers while connected.

## Data retention and team controls

The page refers to the Privacy Center for retention periods, to the Commercial Terms for Team, Enterprise and API users, and to the Consumer Terms for Free, Pro, Max and Ultra users. For teams, it lists managed settings to enforce organizational standards, permission configurations shared through version control, OpenTelemetry metrics, and `ConfigChange` hooks to audit or block settings changes during a session.

## Why this is in scope

Permission modes, the working directory boundary, credential storage and scoped cloud credentials map to Service Identity and Delegated Access. Network command approval, sandbox network isolation and cloud network access levels map to Outbound Data Controls. The retention references and the transcript storage of cloud and Remote Control sessions map to Model Routing and Data Retention. Managed settings and shared permission configurations map to Agent Manifesto.

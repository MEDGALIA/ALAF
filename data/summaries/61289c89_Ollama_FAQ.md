---
id: 61289c89
resource_name: Ollama FAQ
url: https://docs.ollama.com/faq
summarized_date: 2026-12-22
summarized_by: Claude Sonnet 5.5
reviewed_by: "@pbuendia"
---

## Local by default, with settings that change that

Ollama's own FAQ states that the server binds to `127.0.0.1:11434` by default and that the `OLLAMA_HOST` environment variable changes this. It gives Nginx, ngrok and Cloudflare Tunnel examples for exposing the server, and none of them adds access control. Cross-origin requests are allowed from `127.0.0.1` and `0.0.0.0` unless `OLLAMA_ORIGINS` adds more. For outbound model downloads it documents `HTTPS_PROXY`.

The companion [Authentication page](https://docs.ollama.com/api/authentication) states that the local API at `localhost:11434` does not require authentication. Anyone who can reach the port can use it.

## Where data can leave the machine

The FAQ says Ollama does not see prompts or data when it runs locally. Cloud models and web search are the exception: they are processed by Ollama's hosted service, and a signed-in local server forwards `:cloud` model requests to it. The [cloud FAQ](https://docs.ollama.com/cloud/faq) states a zero data retention policy for that service. Setting `OLLAMA_NO_CLOUD=1` (or `disable_ollama_cloud` in `~/.ollama/server.json`) turns cloud features off, at the cost of cloud models and web search.

## Why this is in scope

Ollama is the single-workstation tier of a self-hosted stack, see `7d74fbfe` for how it fits with vLLM and Open WebUI. The cloud settings map to Model Routing and Data Retention: an agent pointed at "Ollama" has only a local destination once cloud features are off. The missing authentication maps to Service Identity and Delegated Access. The vendor documents these facts but gives no hardening steps and publishes no security advisories, so see `aa9078b9` for the reported flaws.

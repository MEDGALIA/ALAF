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

## Reported flaws

Ollama publishes no security advisories of its own. Its flaws are recorded as CVEs in the National Vulnerability Database: [all NVD records mentioning Ollama](https://nvd.nist.gov/vuln/search?sortOrder=6&sortDirection=2&keyword=ollama&resultType=records), which also include other products that mention Ollama. Examples:
- [CVE-2026-5757](https://nvd.nist.gov/vuln/detail/CVE-2026-5757): a crafted model file makes the quantization engine read server heap memory, without authentication, and the leaked memory can be pushed to an outside server. CERT/CC's [note VU#518910](https://kb.cert.org/vuls/id/518910) states that no patch was available at publication, and its interim mitigation is to restrict or disable model upload, keep Ollama on local or trusted networks, and accept only models from trusted, verifiable sources.
- [CVE-2026-7482](https://nvd.nist.gov/vuln/detail/CVE-2026-7482): a similar heap read in the GGUF model loader through `/api/create`, fixed in 0.17.1.
- [CVE-2026-102697](https://nvd.nist.gov/vuln/detail/CVE-2026-102697): an incorrect authorization flaw in the approval mechanism of the experimental agent mode Bash tool, in versions 0.14.0 before 0.31.2.
- [CVE-2026-15685](https://nvd.nist.gov/vuln/detail/CVE-2026-15685): a denial of service in `downloadBlob`, no authentication required.
- [CVE-2025-63389](https://nvd.nist.gov/vuln/detail/CVE-2025-63389): several API endpoints exposed without authentication, in versions up to and including 0.12.3.
- [CVE-2024-37032](https://nvd.nist.gov/vuln/detail/CVE-2024-37032): path traversal through an unchecked digest, fixed in 0.1.34.

## Hardening steps from Rapid7

Rapid7's [Open by Default, Already Occupied: Threat Actors are Renting your Compute](https://www.rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers/) (18 November 2026) covers Ollama servers reachable without authentication and used by strangers, a separate issue from the CVEs above. In a pre-selected sample of 7,675 exposed Ollama servers, 4,209 listed models that appeared to be placed by someone other than the owner. Its steps for operators: bind model runtimes to localhost or a private network; if remote access is needed, put an authenticating reverse proxy or zero-trust layer in front, since "Ollama has no built-in authentication, so this isn't optional"; restrict outbound traffic from model servers to approved registries; keep runtimes current; log and alert on pull, create, copy, push and delete calls; and treat a host holding a stranger's model as compromised, rotating secrets and rebuilding it.

## Why this is in scope

Ollama is the single-workstation tier of a self-hosted stack, see `7d74fbfe` for how it fits with vLLM and Open WebUI. The cloud settings map to Model Routing and Data Retention: an agent pointed at "Ollama" has only a local destination once cloud features are off. The missing authentication and the reported flaws map to Service Identity and Delegated Access. See `e9df6e9d` for the National Vulnerability Database.

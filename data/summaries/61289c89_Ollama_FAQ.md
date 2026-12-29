---
id: 61289c89
resource_name: Ollama FAQ
url: https://docs.ollama.com/faq
summarized_date: 2026-12-22
summarized_by: Patricia Buendia
reviewed_by: "@pbuendia"
---

## Runs locally in localhost:11434 with no authentication

Ollama publishes no security advisories of its own. Its flaws are recorded as CVEs in the National Vulnerability Database: [all NVD records mentioning Ollama](https://nvd.nist.gov/vuln/search?sortOrder=6&sortDirection=2&keyword=ollama&resultType=records), which also include other products that mention Ollama.

Ollama's own FAQ states that the server binds to `127.0.0.1:11434` by default and that the `OLLAMA_HOST` environment variable changes this. It gives Nginx, ngrok and Cloudflare Tunnel examples for exposing the server, and none of them adds access control. Cross-origin requests are allowed from `127.0.0.1` and `0.0.0.0` unless `OLLAMA_ORIGINS` adds more. For outbound model downloads it documents `HTTPS_PROXY`.

The companion [Authentication page](https://docs.ollama.com/api/authentication) states that the local API at `localhost:11434` does not require authentication. Anyone who can reach the port can use it. The FAQ says Ollama does not see prompts or data when it runs locally.

Ollama Cloud is a separate, hosted service. If a local Ollama server is signed in to an ollama.com account, it forwards requests for `:cloud` models there, so that data leaves the machine. Setting `OLLAMA_NO_CLOUD=1` turns this off.

## Reported flaws

These flaws are in the Ollama server program itself. They are present whether or not the server is signed in to ollama.com or uses Ollama Cloud. Examples:
- [CVE-2026-5757](https://nvd.nist.gov/vuln/detail/CVE-2026-5757): a crafted model file makes the quantization engine read server heap memory, without authentication, and the leaked memory can be pushed to an outside server. CERT/CC's [note VU#518910](https://kb.cert.org/vuls/id/518910) states that no patch was available at publication, and its interim mitigation is to restrict or disable model upload, keep Ollama on local or trusted networks, and accept only models from trusted, verifiable sources. NIST lists versions up to and including 0.13.5 as affected and names no fix.
- [CVE-2026-7482](https://nvd.nist.gov/vuln/detail/CVE-2026-7482): a similar heap read in the GGUF model loader through `/api/create`, fixed in 0.17.1.
- [CVE-2026-102697](https://nvd.nist.gov/vuln/detail/CVE-2026-102697): an incorrect authorization flaw in the approval mechanism of the experimental agent mode Bash tool, in versions 0.14.0 before 0.31.2.
- [CVE-2026-15685](https://nvd.nist.gov/vuln/detail/CVE-2026-15685): a denial of service in `downloadBlob`, no authentication required. NIST lists only version 0.7.1 as affected and names no fix.
- [CVE-2025-63389](https://nvd.nist.gov/vuln/detail/CVE-2025-63389): several API endpoints exposed without authentication, in versions up to and including 0.12.3.
- [CVE-2024-37032](https://nvd.nist.gov/vuln/detail/CVE-2024-37032): path traversal through an unchecked digest, fixed in 0.1.34.

## Hardening steps from Rapid7

Rapid7's [Open by Default, Already Occupied: Threat Actors are Renting your Compute](https://www.rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers/) (18 November 2026) covers Ollama servers reachable without authentication and used by strangers, a separate issue from the CVEs above. In a pre-selected sample of 7,675 exposed Ollama servers, 4,209 listed models that appeared to be placed by someone other than the owner. Its steps for operators: bind model runtimes to localhost or a private network; if remote access is needed, put an authenticating reverse proxy or zero-trust layer in front; restrict outbound traffic from model servers to approved registries; keep runtimes current; log and alert on pull, create, copy, push and delete calls; and treat a host holding a stranger's model as compromised, rotating secrets and rebuilding it.

## Why this is in scope

Ollama is the single-workstation tier of a self-hosted stack, see `7d74fbfe` for how it fits with vLLM and Open WebUI. As a self-hosted stack, it avoids sending prompts and data to a third party when its cloud features are off. It covers one route described in the ALAF Checklist under `Model Routing and Data Retention`. The missing authentication and the reported flaws map to Service Identity and Delegated Access. See `e9df6e9d` for the National Vulnerability Database.

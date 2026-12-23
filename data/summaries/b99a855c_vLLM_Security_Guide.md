---
id: b99a855c
resource_name: vLLM Security Guide
url: https://docs.vllm.ai/en/latest/usage/security/
summarized_date: 2026-12-22
summarized_by: Claude Sonnet 5.5
reviewed_by: "@pbuendia"
---

## Network isolation and API protection are left to the deployment

The vLLM project's own security guide states that traffic between nodes (PyTorch Distributed, KV cache transfer, and tensor, pipeline and data parallel communication) is sent unencrypted and accepts connections from anywhere. Any multi-node deployment must therefore sit on an isolated network behind firewall rules, with only the API server's port reachable from outside. The guide also lists ports that bind more widely than expected: the PyTorch TCPStore listens on all interfaces by default, and the optional gRPC interface has no authentication, authorization or encryption.

The `--api-key` option protects only the `/v1`, `/v2`, `/inference` and `/cohere` prefixes. The guide says not to rely on it alone: endpoints such as `/metrics`, `/tokenize`, `/health`, `/pooling` and `/score` are not covered, and the development endpoints switched on by `VLLM_SERVER_DEV_MODE=1` (for example `/update_weights`) are never covered. It recommends a reverse proxy that allowlists the intended endpoints and adds authentication, rate limiting and logging.

## Where data can still leave a self-hosted server

- The server fetches media URLs supplied by clients. Without `--allowed-media-domains` this can reach internal services or cloud metadata endpoints.
- Ray copies the driver's environment variables, including credentials such as `HF_TOKEN`, to remote workers by default.
- The demo code interpreter runs in a container that is not network-isolated by default.
- Prefix caching is a timing side channel between tenants. The guide advises one instance per tenant, or a gateway that scopes cache identifiers.

## Why this is in scope

vLLM is the shared-server tier of a self-hosted stack, serving a team or institution from a VPC or an on-premises cluster. Keeping prompts off third-party services only holds if the server itself cannot be reached or abused, and this guide is the primary source for how it can be. The API-key limits map to Service Identity and Delegated Access, and the media fetching, credential propagation and network-exposure findings map to Outbound Data Controls. It complements the Ollama and Open WebUI resources, see `7d74fbfe` for how the three fit together.

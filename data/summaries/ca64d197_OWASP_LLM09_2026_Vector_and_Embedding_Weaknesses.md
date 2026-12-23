---
id: ca64d197
resource_name: OWASP LLM09:2026 Vector and Embedding Weaknesses
url: https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/
summarized_date: 2026-12-23
summarized_by: Claude Opus 5.5
reviewed_by: "@pbuendia"
---

## The embedding layer is part of the trust boundary

This entry in the OWASP Top 10 for LLM Applications 2026 covers any system that turns content into embeddings and uses similarity search to decide what a model sees. RAG is the best-known case, but the same risks apply to vector-backed agent memory, semantic caches and deduplication. OWASP sums it up as "poisoning makes the system wrong, inversion makes it leak, jamming makes it silent", and a failed access control makes results indiscriminate.

## What goes wrong

- **Cross-tenant leakage**: similarity search often runs over the whole index before access control applies, so a user can infer other tenants' data from result counts, scores and timing. OWASP notes this "succeeds even when every document is correctly tagged and every API call authenticated."
- **Embedding inversion**: stored embeddings can be turned back into source text, so backups and third-party embeddings are as sensitive as the documents.
- **Poisoning and jamming**: anyone who can write to the corpus can plant content that is retrieved for target queries, or a "blocker" document that makes the system refuse to answer.
- **Membership inference**: returning raw scores lets the index reveal whether a record exists.
- **Cache and multimodal poisoning**: similarity thresholds in caches can be gamed, and images can sit near sensitive text queries in shared vector spaces, out of reach of text scanners.

## What to do

- Enforce tenant scope inside the index query, not as a filter after retrieval: "A client-supplied scope is a suggestion, not a control." Use separate indexes for high-sensitivity data and keep mixed-trust content apart.
- Apply access control per chunk, since "a mostly-public document can contain a confidential paragraph."
- Record each chunk's source, ingest time, trust tier and pipeline version, and vet the embedding model.
- Delete embeddings when their source is deleted and confirm it with reconciliation audits. Encrypt them at rest with separately managed keys, and treat embedding-API keys as secrets.
- Keep immutable retrieval logs, avoid returning raw scores, and treat a leak of "embeddings only" as a leak of the source data.

## Why this is in scope

Chunk-level access control and separate indexes for sensitive data map to Remediate Oversharing. Scope enforced by the server rather than supplied by the caller maps to Service Identity and Delegated Access.

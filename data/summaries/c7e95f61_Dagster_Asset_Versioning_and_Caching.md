---
id: c7e95f61
resource_name: Dagster Asset Versioning and Caching
url: https://docs.dagster.io/guides/build/assets/asset-versioning-and-caching
summarized_date: 2026-12-08
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## Code version, data version, and provenance

Dagster's documentation explains its asset versioning system. In Dagster, an asset is a persisted
output, such as a table or a file, that a pipeline produces, and materializing an asset means
running the step that produces or updates it. Every asset materialization can carry a
`code_version`, the version of the code that computed it, and a `data_version`, the version of
the resulting data. Dagster compares these against the previous materialization to predict
whether re-running would actually change the output, avoiding redundant computation.
`DataProvenance` returns the `code_version` and the `input_data_versions` behind an asset's most
recent materialization, so what produced a given result can be traced and checked later.

## Why this is in scope

Dagster's code and data versioning gives a concrete, traceable record of what produced a given
asset, which is why it maps to the checklist's Provenance and Reversibility item. It answers
whether re-running a pipeline step would change the result and which inputs produced the current
one. Human approval of an agent's actions is a separate concern, covered by the Human Approval
Gate item instead.

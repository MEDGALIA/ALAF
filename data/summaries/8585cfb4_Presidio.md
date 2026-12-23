---
id: 8585cfb4
resource_name: Presidio
url: https://presidio.dataprivacystack.org/
summarized_date: 2026-12-23
summarized_by: Claude Opus 5.5
reviewed_by: "@pbuendia"
---

## Detection and de-identification are separate steps

Presidio is an open-source toolkit for finding and removing personal information, now a community-owned project under Data Privacy Stack. It has four parts: the **Analyzer** finds PII in text, the **Anonymizer** de-identifies what was found, an image redactor handles PII in images through OCR, and a structured module handles tables and semi-structured data.

The Analyzer only detects. It returns a list of findings, each with an entity type (such as `PHONE_NUMBER`), start and end positions, and a confidence score. Detection combines regular-expression recognizers with context words and validation logic, and named-entity models through spaCy (the default), Stanza or Hugging Face. New entity types can be added with custom recognizers.

The Anonymizer then applies an operator to each finding: replace, redact, hash (salted), mask, encrypt, a custom function, or keep. Only encryption is reversible, through a decrypt operator.

## Fit for the two checklist items

For **Deidentify Data**, the Analyzer and Anonymizer together clean a dataset before an agent can reach it, and the same configuration can be rerun on new data.

For **Runtime PII Screening**, the Analyzer reports findings without changing the data, so the findings can go to a reviewer while the agent receives only the decision. Presidio runs as a Python library, an HTTP service or a Docker image, so it can sit as a separate service the agent cannot read, inside a self-hosted or air-gapped deployment.

## Limits

The project states that "there is no guarantee that Presidio will find all sensitive information." Detection quality depends on the language model, the entity types configured and the data.

## Why this is in scope

It is self-hostable, so it can run in third-party API, self-hosted and air-gapped deployments. It maps to Deidentify Data through the Analyzer and Anonymizer, and to Runtime PII Screening through the Analyzer.

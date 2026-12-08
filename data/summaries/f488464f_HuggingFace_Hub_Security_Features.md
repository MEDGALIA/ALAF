---
id: f488464f
resource_name: HuggingFace Hub Security Features
url: https://huggingface.co/docs/hub/main/en/security
summarized_date: 2026-12-08
summarized_by: Claude Sonnet 5
reviewed_by: "@pbuendia"
---

## Hub-wide account and repository security

HuggingFace's own security documentation describes the Hub's account and repository security
features: access tokens, two-factor authentication, single sign-on, and resource-group-based
access control for teams. It also describes automated scanning on every uploaded file: malware scanning, secrets
scanning, and pickle scanning, which checks files saved in Python's pickle format. Pickle scanning
matters specifically for a pickle-format model checkpoint (a checkpoint is a saved copy of a
trained model's parameters, the file that lets you load a model without retraining it): unlike a
plain data file, loading a pickle file runs code to reconstruct whatever was saved, so a pickle
file crafted by an attacker can execute arbitrary code the moment it is loaded, before any other
safeguard in the pipeline gets a chance to act.

## Why this is in scope

The access-control features (tokens, SSO, resource groups) map to the checklist's Service Identity
and Delegated Access item. The artifact-vetting feature, scanning a third-party model or dataset
file before it is ever loaded, does not yet map to any ALAF checklist item. Every existing item
covers an agent that is already running safely. No item covers agent model ingestion at runtime
and whether the model data is safe to load. This is most relevant for an implementation that lets
an agent autonomously choose and download a model checkpoint as part of handling a live task, a
pattern seen more in research and benchmark-harness pipelines than in deployed consumer apps that
simply call a fixed model's API.
Treat it as a pre-deployment, implementation-time gate rather than a runtime agent control.

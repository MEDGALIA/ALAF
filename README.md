# ALAF
## Agentic Landscape Assessment Framework

ALAF (Agentic Landscape Assessment Framework) is an open-source framework
for guiding agentic approaches to research data analysis and data sharing using
structured knowledge and current-event intelligence.

The framework will use GitOps and agentic workflows to help maintain and update
its knowledge base VT Radar and support the development and evolution of the framework.
Agents may identify relevant changes, propose updates, and provide guidance,
but changes to the framework and knowledge base will require human review and
approval. VT Radar acts as an up-to-date manifesto focused on agentic best practices 
guarded by data governance and data protection rules that agents must follow.

Human experts, including members of the research data community, remain in the
loop to validate agent-proposed changes and maintain the quality, relevance,
and provenance of the framework and its underlying knowledge.

## Scope

ALAF evaluates agentic system architecture and implementations used on scientific research data, it does not write or replace regulatory policy (HIPAA, GDPR, institutional IRB rules, etc.). A VT Radar resource counts as compliance-relevant if it helps keep data safe and describes access control, PII handling, leak prevention, whether or not it names a specific regulation.

## VT Radar Curator

The VT Radar knowledge base is browsed and edited at
**[medgalia.github.io/ALAF](https://medgalia.github.io/ALAF/)**.

Anyone can browse, search and filter it without signing in. Editing needs a GitHub account with
write access to this repository, granted to VANTAGE Working Group (WG) collaborators, and every
change becomes a pull request another curator reviews. See
[user_guides/VT_RADAR.md](user_guides/VT_RADAR.md).

## ALAF Readiness Checklist

Use this self-assessment before giving AI agents access to organizational data. Apply it to a named deployment and data scope.
Record the evidence for each result. For model routes, record authorization, effective retention and the result of the outbound test as separate evidence.


- Read it in the browser: [ALAF Readiness Checklist](https://medgalia.github.io/ALAF/#checklist)
- Read the source file: [data/alaf/ALAF_CHECKLIST.md](data/alaf/ALAF_CHECKLIST.md)

## Status

**Early development / experimental**

ALAF is currently being developed as an open-source project in alignment
with proposed activities for the VANTAGE WG.


## Objectives

ALAF aims to provide a lightweight and extensible framework for:

- Guiding agentic approaches to research data analysis and data sharing.
- Maintaining structured, machine-readable knowledge about relevant technologies, practices, and developments.
- Incorporating current-event intelligence to keep knowledge relevant as the research data landscape evolves.
- Using GitOps and agentic workflows to propose and manage updates to the framework and its knowledge base.
- Keeping humans in the loop, with proposed changes requiring human review and approval before they become part of the framework or knowledge base.
- Supporting transparent, reproducible, and community-informed development.

## Architecture

The framework is designed around several complementary components:

- **Structured Knowledge Base**: Curated, machine-readable information that provides the foundation for agentic analysis and guidance.
- **Current-Event Intelligence**: Information about emerging developments, technologies, and practices that can inform proposed updates to the knowledge base.
- **Agentic Workflows**: Agents that analyze available information, identify potential changes, and propose updates or improvements to the framework.
- **GitOps**: Version-controlled workflows for managing proposed changes, preserving provenance, and enabling reproducible review.
- **Human-in-the-Loop Review**: Human experts review and approve agent-proposed changes before they are incorporated into the framework or knowledge base.
- **Extensible Framework**: A modular foundation that can evolve as new research data needs, technologies, and agentic capabilities emerge.

## Repository

This repository contains the technical implementation of ALAF, including
the structured and machine-readable representations of the VT Radar knowledge
base, agentic workflows, and supporting tools for maintaining and evolving the
framework.

The repository is designed to support GitOps-based development, with agent-
proposed changes subject to human review and approval.

## License

The ALAF software is licensed under the [BSD 3-Clause License](LICENSE).

The VT Radar knowledge base and other datasets are licensed under the
[CC BY 4.0: Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

Future formal RDA Recommendations produced through the framework are intended
to be licensed under [CC BY 4.0: Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/),
as appropriate to the applicable RDA process and requirements.

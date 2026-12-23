---
id: 5f3954c2
resource_name: Anthropic Project Glasswing
url: https://www.anthropic.com/glasswing
summarized_date: 2026-12-23
summarized_by: Claude Opus 5.5
reviewed_by: "@pbuendia"
---

## An AI model that finds vulnerabilities faster than they can be patched

Anthropic announced Project Glasswing on April 7, 2026, to put an unreleased model, Claude Mythos Preview, to work on defensive security. Anthropic reports that the model found thousands of high-severity vulnerabilities, including zero-days in every major operating system and web browser, most of them "entirely autonomously, without any human steering." Examples include a 27-year-old OpenBSD bug that let an attacker remotely crash a machine, and a 16-year-old FFmpeg flaw in a line that automated testing had exercised five million times.

Access is restricted. The launch partners include AWS, Apple, Cisco, CrowdStrike, Google, the Linux Foundation, Microsoft and NVIDIA, with over 40 more organizations that maintain critical software. Anthropic says it does not plan to make Mythos Preview generally available until safeguards can block its most dangerous outputs, because such capabilities "will inevitably" spread beyond responsible actors. It committed up to $100M in usage credits and $4M to open-source security groups. An October 2026 update moved members into the Specialized Access tier of an expanded Cyber Verification Program.

## The bottleneck is patching, not finding

Anthropic's May 22, 2026 update put numbers on this. A scan of over 1,000 open-source projects found an estimated 6,202 high- or critical-severity vulnerabilities, and partners reported more than ten thousand more. Of 530 high- or critical-severity bugs disclosed to maintainers, 75 had been patched. A fix took about two weeks on average, and some maintainers asked Anthropic to slow its disclosures. In Anthropic's words, the work is "now limited by how quickly we can verify, disclose, and patch the large numbers of vulnerabilities found by AI."

Anthropic's advice to defenders: shorten patch testing and deployment, apply the NIST and UK NCSC critical controls, harden default network configurations, enforce multi-factor authentication, and keep comprehensive logs.

## Why this is in scope

It reports how quickly an AI model finds flaws in open-source software and how many of the reported flaws remain unpatched. Self-hosted agent deployments run on open-source servers such as Ollama, vLLM and Open WebUI, which have their own rows in the Knowledgebase.

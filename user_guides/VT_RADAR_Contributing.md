# Contributing to the VT Radar

What may be added to the VT Radar, and how to write a summary. For the UI steps themselves, see
[VT_RADAR.md](VT_RADAR.md).

## What you can add

A resource is in scope if it is compliance-relevant: it helps keep data safe and describes access
control, PII handling, or leak prevention, whether or not it names a specific regulation. See
[Scope](../README.md#scope) for the full statement.

## What you cannot add

- **Duplication**: the topic is already covered by an existing resource.
- **Not relevant**: fails the scope test above.
- **Heavy overlap**: shares 70% or more of its content with an existing resource.
- **Too old**: published more than 3 years ago, with no strong reason to include it anyway. The
  agentic AI field moves fast; a dated resource usually describes capabilities or risks that no
  longer match current practice.

Search the table first. If a close match exists, add to or correct that resource's summary
instead of adding a new row.

## How to write a summary

Summaries live in `data/summaries/`, one file per resource, named `<id>_<resource name>.md`. The
UI writes the front matter (`id`, `resource_name`, `url`, `summarized_date`, `summarized_by`,
`reviewed_by`) for you, never type it by hand. `reviewed_by` is filled in when a curator approves
the change, not by you.

Summaries have a limit of 5000 characters, white space included. The editor shows a running count
next to the Write tab.

Write the body in plain Markdown. Say what the resource covers and why it is compliance-relevant;
skip sections unrelated to that.

## Before you submit

- [ ] Checked the table for an existing resource on the same topic.
- [ ] Confirmed it passes the scope test above.
- [ ] Confirmed it does not heavily overlap with an existing entry.

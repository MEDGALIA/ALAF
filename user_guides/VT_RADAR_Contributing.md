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
- **A single vulnerability**: one CVE or one advisory does not get its own row. Add it as an
  example to the summary of the affected product's row, linked to its page in the
  [National Vulnerability Database](https://nvd.nist.gov/vuln/), which has its own row.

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

## Describe the source

Three fields say where the resource comes from. The drawer shows them under Classification.

- **Source Class:** who wrote the page. Pick the closest of Standards Body or Regulator, Vendor or Open-Source Project, Independent Research, Institution, or Consortium or Working Group. News and blog coverage is not added as a row.
- **Trust Rating:** answer four yes/no questions about the page.
  1. **Primary:** did the author make or measure the thing themselves?
  2. **Independent:** does the author have no commercial or institutional stake in the conclusion?
  3. **Verifiable:** does it state its method, versions and dates, and link its evidence?
  4. **Current:** was it published or reviewed in the last 12 months, or is it tied to a current version?

  **High** needs a yes on Independent and 3 or 4 yes in total. **Medium** is 2 yes, or 3 yes without Independent. **Low** is 0 or 1 yes. The scale follows the confidence scales in [STIX 2.1, Appendix A](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html#confidence-scales). A curator confirms the rating when approving.
- **Regional Applicability:** which law or data-residency regime the content applies to, not where it was written. Use **Global** when it is not tied to one.

When several pages report the same finding, add one row for the highest-rated primary source and cite the others in its summary.

## Before you submit

- [ ] Checked the table for an existing resource on the same topic.
- [ ] Confirmed it passes the scope test above.
- [ ] Confirmed it does not heavily overlap with an existing entry.
- [ ] Picked a Source Class and Regional Applicability, and answered the four trust questions.
- [ ] For each ALAF Checklist item you mapped, added the resource's link to that item's VT Radar resources line in `data/alaf/ALAF_CHECKLIST.md`. Otherwise the `checklist-drift` check turns red on the pull request.

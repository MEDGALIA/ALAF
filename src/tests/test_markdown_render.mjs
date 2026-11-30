// Renders data/alaf/ALAF_CHECKLIST.md through docs/markdown.js and asserts each
// construct the checklist uses. Run after any change to markdown.js. (#40)
import { readFileSync } from "node:fs";

const repo = new URL("../../", import.meta.url);
const { parseFrontMatter, renderMarkdown, slug } = await import(
  new URL("docs/markdown.js", repo).href
);

const raw = readFileSync(new URL("data/alaf/ALAF_CHECKLIST.md", repo), "utf8");
const { meta, body } = parseFrontMatter(raw);
const html = renderMarkdown(body);

const count = (re) => (html.match(re) || []).length;
const checks = [];
const check = (name, cond, extra = "") => checks.push({ name, ok: !!cond, extra });

check("front matter parsed", meta.title === "ALAF Readiness Checklist");
check("front matter stripped from body", !body.startsWith("---"));
check("front matter keys absent from html", !html.includes("updated_by"));

// v0.2, 9 items: counts below are the live file's actual shape, not a
// hardcoded target. Re-run this test after editing the checklist and update
// these if the new count is deliberate. (#45)
check("task checkboxes rendered", count(/<input type="checkbox" disabled/g) === 36,
  String(count(/<input type="checkbox" disabled/g)));
check("no literal bracket syntax left", !html.includes("[ ] Yes"));
check("every task box is unchecked", !html.includes("disabled checked"));

check("tables rendered", count(/<table>/g) === 3, String(count(/<table>/g)));
check("no raw pipe rows", !/<p>\|/.test(html));
check("table header cells", html.includes("<th>Result</th>"));

check("rules rendered", count(/<hr>/g) === 11, String(count(/<hr>/g)));
check("no literal rule paragraphs", !html.includes("<p>---</p>"));

check("heading ids emitted", html.includes('id="access-granting-mechanisms-to-audit"'));
check("slug matches GitHub", slug("Appendix A: Glossary of Terms") === "appendix-a-glossary-of-terms",
  slug("Appendix A: Glossary of Terms"));
check("anchor link kept and same-tab",
  html.includes('<a href="#access-granting-mechanisms-to-audit">Appendix A</a>'));

// Synthetic, not dependent on the checklist containing an escaped asterisk
// today, so this cannot go stale the way the old fixed-text assertion did.
// A single unpaired \* (a footnote marker, the real use case) is the claim;
// an escaped char that could still pair with a later literal * is a
// separate, unsupported case and not asserted here.
const escTest = renderMarkdown("Footnote marker\\*");
check("escaped asterisk unescaped", !escTest.includes("\\*"), escTest);
check("escaped asterisk still visible as text", escTest.includes("marker*"), escTest);
check("real emphasis still works", renderMarkdown("*word*").includes("<em>word</em>"));

// The checklist's own stable-id comments must never leak into the page.
check("alaf-id comment hidden", !html.includes("alaf-id"));

check("external links open a new tab", /href="https:[^"]*" target="_blank"/.test(html));
check("no javascript: urls", !/javascript:/i.test(html));
check("no unescaped script tag", !/<script/i.test(html));

const failed = checks.filter((c) => !c.ok);
for (const c of checks) {
  console.log(`${c.ok ? "PASS" : "FAIL"}  ${c.name}${c.extra ? "  -> " + c.extra : ""}`);
}
console.log(failed.length ? `\n${failed.length} FAILED` : "\nALL PASS");
process.exit(failed.length ? 1 : 0);

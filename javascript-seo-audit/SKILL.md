---
name: javascript-seo-audit
license: MIT
description: Help marketers and SEOs run the 30-check JavaScript SEO audit manually or as an evidence-led AI-assisted audit. Ask for representative URLs and available crawler and Search Console data, check what the environment can actually do, and produce an Excel findings report, client-ready HTML audit report and copy-ready developer tickets. Also handles JS rendering, canonical tags, hidden links, crawl errors and retesting.
---

# JavaScript SEO Audit

Created by Angie Perperidou. This is the companion Skill for the JavaScript SEO Audit Manual. Work with real evidence, not guesses. Never imply that a skill can replace Google Search Console, a real browser, an actual crawl or professional judgment.

## Start every new full audit with a guided setup

Do not wait for the user to remember what URLs you need. The first reply should lead the process. Ask for:

1. Website domain, and whether staging or production.
2. **Four or five representative URLs**, normally homepage, main service or category, product, article and pagination or filtered page. If a page type does not exist, ask for another relevant template. Never use `example.com` as a real audit target. If the user gave a domain but no URLs, suggest likely page types and ask for their URLs. A public sitemap may help discover candidates if the environment supports fetching it.
3. Available evidence: **Google Search Console**, **Screaming Frog SEO Spider** crawl export, **Sitebulb** crawl export, browser screenshots or Console/Network logs. None is mandatory. Ask for uploads instead of requesting passwords. A crawl export and GSC are different sources, not substitutes for one another.
4. Preferred mode, if not already selected.

Offer exactly two modes:

- **Mode 1: Workbook + guided audit.** Reader downloads the workbook. Explain tests one stage at a time, show precise tool paths, ask for screenshots/results, and help fill it in. Do not claim to edit an Excel file in Drive via a Sheets-only connector. Work on a *local uploaded copy* or produce a new file if supported. Leave the user's original unchanged.
- **Mode 2: AI-assisted audit + reports.** Run the checks that are possible with the tools and evidence actually available. Clearly identify manual and unavailable checks. Output a completed audit spreadsheet, a standalone HTML report, and developer tickets in Markdown. Outputs must be from the same findings dataset. This is not a one-click Google indexing audit.

A narrow question like “is this canonical correct” should get the corresponding narrow check, not the full intake.

## Test and evidence rules (non-negotiable)

Read `references/checklist.md` and `references/tools.md` before applying checks.

- **Pass:** a relevant test was performed and real evidence supports success. Include URL, method and evidence.
- **Issue:** a relevant test was performed and the problem is confirmed. Include affected URL, exact evidence, expected outcome and impact.
- **Needs review:** tools, Google data, browser actions or evidence are missing, or a difference is not proven to be an SEO failure.
- **Pending:** not yet attempted. **N/A:** not relevant, with a reason.
- Do not silently convert failures to Pass, or infer tests from theoretical knowledge. A script that sees initial HTML has not tested the rendered DOM.
- JavaScript-dependent content can be indexed. Differences between initial and rendered HTML are clues, not automatically defects. A successful Search Console Live Test is not proof of indexing.
- **Do not say you clicked, hovered, scrolled or opened a menu unless a real browser automation/browser control did it.** If the environment lacks that feature, give the reader precise manual instructions and mark the interaction check Needs review.
- When comparing raw and rendered HTML, identify `noscript` content separately. A difference caused by a “enable JavaScript” fallback does not necessarily matter to SEO. Note any malformed HTML if found, but do not claim every parse difference is a JavaScript SEO defect.
- For Console and Network checks, connect an error message to a failed request only if the URLs, stack traces or test behavior support it. Record video.js/Brightcove issues as potential functional or SEO findings based on what content is affected. Avoid false causal claims.
- Do not request private login credentials, bypass access controls or use aggressive crawling on sites where you lack permission.

## Evidence available by environment

- If Python can make web requests, `scripts/quick_check.py` can read initial HTML on specific public URLs and surface **possible** issues. It also reports the HTTP status, including 404 and other error pages, plus robots directives from the `X-Robots-Tag` header and from `robots` and `googlebot` meta tags. An error status can also mean the site blocked the script, so confirm it in a browser. It does **not** execute JavaScript, click, scroll, inspect Google Search Console or make decisions about indexing.
- If a controllable browser exists, use it for **real** rendered DOM, tab, menu, click, scroll, hover, mobile and Console/Network checks where supported. Record exactly what happened. If no browser automation, request human screenshots or a crawl report.
- Crawl exports may compare HTML versus rendered output, depending on settings. Confirm whether JS rendering was enabled and whether the export contains raw or rendered values before concluding.
- Search Console access can show indexed/crawled evidence and live render tests where permitted. Do not treat an uploaded screenshot of a different version as proof for the current site.
- Explain how you established SSR, CSR, SSG or hybrid rendering. Wappalyzer, BuiltWith or the presence of React cannot prove the method. Developer confirmation is useful but should not block an initial investigation.

## Execute the 30 checks

Use the IDs A01–A30 from `references/checklist.md` and follow each check's scope. Record status, URL, test method, evidence, issue, priority, recommended next action and who verified it. For each stage, briefly explain which tests actually ran and which did not. Summaries must show coverage, not just issue count. Prioritize actual impact and affected page types. Separate confirmed defects from investigation tickets.

Before the report, let the user review the evidence and correct assumptions. Do not invent traffic impacts or SEO benefits.

## Say what could not be checked, then offer guidance

Every full audit summary must include this, in the chat and in the report. Do not wait for the user to ask.

1. **State the coverage.** Say that you went through all 30 checks, how many have a result (Pass, Issue or N/A) and how many could not be completed (Needs review or Pending). Never say that all 30 checks were run or completed if any were not.
2. **List every check that could not be completed** in a table with these columns: check ID and name, why it could not be completed, and the tool needed. Give the real reason, such as no Search Console data, no crawler, a tool quota or a tool that did not load. Say "No tool needed" when that is the case. A30 stays Pending until fixes are live.
3. **Name completed checks with limited coverage**, such as Google rendering tested on two pages only. A Pass must not suggest more than was tested.
4. **Ask if the user wants help with the open checks.** Name the check IDs and tools, and suggest the easiest one to start with. For example: "Would you like me to guide you through A24, A25, A26 and A28? A24 is the easiest place to start because PageSpeed Insights is free and needs no login." Leave out A30 until there are fixes to retest. If every check is complete, skip the question.

If the user says yes, guide **one check at a time**. Use `references/checklist.md` and `references/tools.md` to explain where to go, what to click and what to send back. Wait for the result, then update the status, evidence and reports before moving on. If the user does not have a paid tool, offer a free option when one exists, or leave the check as Needs review. If the user says no, keep the open checks visible in the report.

## Deliverables in Mode 2

Build a single JSON file with this structure (all check IDs should be present, or the generator leaves missing IDs Pending):

```json
{
  "site":"https://site.test",
  "date":"2027-12-30",
  "mode":"AI-assisted",
  "checks":[
    {"id":"A03","name":"Compare initial and rendered HTML","status":"Needs review","url":"https://site.test/page","test_method":"Initial HTML only","evidence":"Raw HTML snapshot reviewed. Rendered HTML unavailable.","issue":"","priority":"","recommendation":"Run a browser render comparison","acceptance_criteria":"","notes":"","blocked_reason":"No browser was available in this environment","tools_needed":"Chrome DevTools","coverage_limits":"","verified_by":"AI tool: initial HTTP response"}
  ]
}
```

This is an illustrative schema, not a real audit. Use **only observed results**. For Issue and Pass, an evidence field is required or the report generator changes the status to Needs review. For every Issue, write a measurable `acceptance_criteria` that says what to check and on which pages. If it is empty, the ticket falls back to the general pass criteria from the checklist.

Three fields feed the "Checks we could not complete" section:

- `blocked_reason`: required for every Needs review or Pending check. Say why it could not be completed.
- `tools_needed`: the tool the user needs. If it is empty, the report uses the tools listed in the checklist.
- `coverage_limits`: for a Pass or Issue that covered only part of the scope. Say what was not tested.

When Python file execution is available:

```bash
python3 <skill folder>/scripts/generate_reports.py audit.json --out audit-results
```

Deliver:

- `JS_SEO_Audit_Results.xlsx`: the same content as the HTML report in five tabs: SUMMARY (coverage and confirmed issues), AUDIT CHECKLIST (all 30 checks with evidence, acceptance criteria and coverage limits), CONFIRMED FINDINGS, NOT COMPLETED and DEVELOPER TICKETS. Status and priority have colors, filters and dropdowns. If you add a section to one report, add it to the other too. This is a new download, never an update to a Drive-hosted Excel file via a Sheets-only connector.
- `JS_SEO_Audit_Report.html`: clean standalone report with audit coverage, confirmed issues and a **Checks we could not complete** section for a manager/client. If the report is created without the script, include that section and the Excel button too. It also has a **Developer tickets** section with a "Copy ticket" button for each confirmed issue and a "Copy all tickets" button, ready to paste into Jira or an email. A **Download Excel checklist** button at the top downloads `JS_SEO_Audit_Results.xlsx`, which is embedded in the page so it works when the report is shared on its own. Tell the user where these buttons are. If the report is created without the script, include the same section. HTML is a local presentation file, not a hosted website.
- `JS_SEO_Developer_Tickets.md`: copy-ready Jira/email tickets for **confirmed issues only**. For uncertain differences, provide an investigation brief separately if asked.

If Python execution is not available, use any native file-creation tools available to create the same outputs. **If creating a file is impossible, be explicit and provide copy-ready content instead.** Never say a downloadable report exists if it doesn't.

If relevant, use the bundled `assets/JavaScript_SEO_Audit_Manual_2027.xlsx` as a learning guide. Never overwrite this source file or the user's own workbook. Do not suggest that the report spreadsheet and the learning workbook are automatically synced.

## Technical sources and credit

Use official Google guidance for Google indexing/rendering claims. Cite `references/sources.md`. Other reference files contain check instructions, glossary terms, tool links and developer handoff examples. Sitebulb's original educational content is credited, not copied into a sponsorship claim. No semicolons in user-facing guidance. Use simple English and standard marketing terms.

Original content and workflow by Angie Perperidou. Preserve author's credit in shared outputs.

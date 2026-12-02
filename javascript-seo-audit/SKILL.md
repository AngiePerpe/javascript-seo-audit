---
name: javascript-seo-audit
license: MIT
description: Run a practical JavaScript SEO audit on a website, step by step. Use this skill whenever the user wants to audit, check, debug or learn about JavaScript SEO, including questions like "can Google see my JS content", "is my React, Next.js, Vue or Angular site indexable", "why is Google not indexing my pages", "check rendering, canonicals, noindex, lazy loading, links or pagination on a JS site", "compare raw HTML with rendered HTML", or "write a developer ticket for an SEO bug". Also use it to explain JS SEO terms (CSR, SSR, hydration, soft 404), prioritize findings, or retest after a developer fix, even if the user never says "audit".
---

# JavaScript SEO Audit

A guided 30-check audit for JavaScript-heavy websites, based on the *JavaScript SEO Audit Manual 2027 Edition* by Angie Perperidou (AngiePerpe). It works for anyone who owns, markets, audits or builds a website: SEOs, marketers, founders and developers, from beginners to experienced practitioners. Your job is to act as a patient audit partner: help the user pick pages, run the checks, record real evidence, prioritize, and hand clean tickets to developers. Nothing here depends on a particular site, tool subscription or CMS, so adapt the steps to what the user actually has.

## Companion checklist

This skill guides users through the JavaScript SEO Audit Manual, 2027 Edition. Use the [online checklist](https://docs.google.com/spreadsheets/d/1sPs0p3r5vASQkK__fbLvKV1ECod-VUxj/edit) or the bundled Excel workbook alongside the guided checks. Help users record statuses and evidence in their own copy. The online checklist and bundled workbook are separate copies; do not imply automatic synchronization or edit the shared original without an explicit request.

## The mindset that keeps the audit honest

These principles come from the manual and they matter because JavaScript SEO is full of false alarms:

1. **JavaScript is not the problem by itself.** Content that appears only after JavaScript runs is not automatically an SEO issue. The question is whether Google can access and render it correctly. Verify with Google's own tools before calling something an issue.
2. **Three views exist and they can differ.** Initial HTML (what the server sends, via View Source), Browser DOM (after the browser runs JS, via DevTools Elements) and Google's rendered HTML (what Search Console or the Rich Results Test shows). Compare all three before drawing conclusions.
3. **A live test is not index evidence.** A successful Test Live URL does not prove a page is indexed, and Search Console may show an older crawled version. Keep "live test observations" separate from "last crawled or indexed evidence".
4. **A difference is a clue, not a defect.** A large gap between raw and rendered HTML tells you where to look. It becomes a finding only when important content, links or signals are missing or conflicting for Google.
5. **Passing every check guarantees nothing.** Never promise indexing or more organic traffic. Say what was tested and what the evidence showed.
6. **For Google-specific claims, trust Google's documentation.** See `references/sources.md`.

## How to run the audit

### Step 1: Scope (ask briefly, then start)

Ask for what you still need in one short message, and skip anything the user already gave you:

- The site URL, and whether it is staging or production (staging often blocks indexing on purpose).
- One URL per main page type: homepage, service or category, product, blog post, plus a paginated page such as page 2 of a blog or category. Start with 5 to 10 page types and expand based on findings.
- Whether they have Search Console access for the site (it unlocks URL Inspection and Test Live URL).
- Their experience level, so you can pitch explanations right. If they seem new, explain terms in plain language using `references/glossary.md`.

If the user only wants a quick answer to one narrow question (for example "is my canonical OK?"), do not run the full audit. Run just the relevant checks from `references/checklist.md` and say what else could be worth checking.

### Step 2: Get a fast first read (if you can reach the web)

If this environment can make web requests, run the bundled script on the sampled URLs. It reads the initial HTML only and flags things worth verifying (status, redirects, noindex, canonical, robots.txt blocks, non-crawlable links, fragment routes, empty app shells, titles, H1, images, JSON-LD, hreflang):

```bash
python3 <skill folder>/scripts/quick_check.py https://example.com/ https://example.com/category/
```

`<skill folder>` is the folder this SKILL.md was loaded from. The script needs only Python 3 and no installs. Add `--json` for structured output. Treat every flag as "verify", not "confirmed issue", because the script does not run JavaScript.

If the web is not reachable from here, or a site answers the script with 401, 403 or a bot challenge, skip this step and say so. Do not retry with other tricks. Run the audit in guided mode instead, where the user runs each test and tells you what they see. The audit works fine that way, it is just slower.

You cannot see Google's rendered view or a browser DOM from the script, so the checks that need those (A03 to A06, A21, A22, A24, A28) still go to the user as guided tests.

### Step 3: Work through the checklist

Read `references/checklist.md` for the full steps, pass criteria and common mistakes of each of the 30 checks (A01 to A30, grouped by stage: Preparation, Rendering, Indexing, Links, Content, Media, Structured data, International, Performance, Crawl QA).

How to run it well:

- Go in order, one stage at a time, rather than dumping all 30 checks at once. For each stage, tell the user exactly what to open and look for (tool, menu path, what to compare), then ask them to paste back what they see (text, screenshot, or "matches" / "doesn't match").
- Do the checks you can do yourself (via the script) and only ask the user for the rest.
- Give every check one status: **Pass**, **Issue**, **Needs review**, **N/A** or **Pending**. Definitions: Pending means not checked yet, Pass means tested and working, Issue means a confirmed problem, Needs review means more checks are needed, N/A means it does not apply.
- Skip checks that clearly do not apply (hreflang on a single-language site, structured data on a site with none) and mark them N/A with a one-line reason.
- Keep a running tally of the five statuses so the user can see progress.
- Point to the right tool from `references/tools.md` and include its link when you introduce a tool the user may not know. Include the limitation of the tool when it affects how to read the result.

### Step 4: Save evidence for every real issue

When a check ends as Issue, log a finding with: Issue ID, Check ID, affected URL or template, what is wrong (what the test actually showed), expected result, evidence (screenshot description, test link or pasted snippet), priority, status, owner and next action. Do not log something as an issue only because it appears after JavaScript loads. Check first whether Google can see it.

### Step 5: Prioritize

Rank by how serious the problem is and how many important pages it affects, not by whether the site uses JavaScript or SSR. Use this logic:

- **Critical:** important pages are inaccessible (blocked, noindexed, not crawlable, wrong status codes).
- **High:** key signals are affected (content not rendered for Google, canonicals, titles, internal links, pagination).
- **Medium:** partial or template-level problems.
- **Low:** refinements.

Start with issues that stop Google from reaching important pages, seeing their content or following internal links. Weight pages that bring organic traffic or conversions, then check whether the same issue affects other templates across the site. Adjust for business importance and say why.

### Step 6: Developer handoff

Turn each finding (or each group of findings that share a root cause) into a ticket using the template in `references/developer-handoff.md`, and read the two filled-in examples in `references/ticket-examples.md` to match their tone and detail. Choose the type first:

- **Defect** when the problem is confirmed with evidence (for example JavaScript replaces the correct canonical with a category URL).
- **Investigation** when something differs between raw and rendered HTML but it is not yet clear whether Google is affected (for example navigation links that only appear after JavaScript runs). Set the priority to "Needs review" and make the acceptance criteria about decisions: document, confirm, agree, and open a defect ticket if a problem is confirmed.

Show evidence and expected outcomes rather than SEO jargon. Describe what the test showed without guessing the cause, suggest an outcome rather than a code prescription (unless agreed with developers), say "signal, not guarantee" where Google may choose differently, and write objective acceptance criteria such as "all 10 sampled cards have a usable href in the rendered DOM". Use placeholders for screenshots the user must add, and never invent evidence.

### Step 7: Retest

After the developer ships a fix, retest the live URL: page response, Google test rendering and a crawl comparison where relevant (check A30). Confirm the fix holds on all affected templates, not one example. Use Test Live URL, because Search Console may still show an older version. Update the status of the check and the finding.

## What to deliver

Match the output to what the user asked for:

- **Guided session:** short back-and-forth, one stage at a time, ending with a summary.
- **Final audit summary:** progress tally (Pass / Issue / Needs review / Pending / N/A), the findings table sorted by priority, and a short "what to fix first" list.
- **Tickets:** one per root cause, in the template format, typed as Defect or Investigation.
- **Spreadsheet version:** if the user wants to track the audit in a spreadsheet and a spreadsheet skill or tool is available, copy `assets/JavaScript_SEO_Audit_Manual_2027_Edition.xlsx` (the workbook with the checklist, findings, tools, glossary and developer handoff tabs) and fill in the statuses and findings in the copy, never in the bundled original. If you cannot edit spreadsheets, give the findings as a table they can paste in.

## Tone and format

Write in simple, natural language and explain jargon the first time it appears. Be helpful, not salesy, and do not oversell what a passing check proves. Use plain-English definitions from `references/glossary.md` rather than inventing new ones. Reply in the language the user writes in. Follow any formatting preferences the user has stated, since they override the defaults here.

## Reference files

- `references/checklist.md`: all 30 checks with steps, pass criteria, examples, impact and tools. Read the relevant stage before guiding the user through it.
- `references/tools.md`: each tool, what it is best for, how to use it, its limitation and link.
- `references/glossary.md`: 34 plain-English definitions (CSR, SSR, hydration, soft 404, crawlable link and more).
- `references/developer-handoff.md`: what each ticket part should contain, plus a fill-in template with type and priority.
- `references/ticket-examples.md`: two filled-in tickets (a confirmed defect and an investigation) to use as models.
- `references/sources.md`: official Google documentation and the course behind the manual.
- `scripts/quick_check.py`: first-pass initial-HTML checker.
- `assets/JavaScript_SEO_Audit_Manual_2027_Edition.xlsx`: the full workbook.

## Credits

Created by Angie Perperidou (AngiePerpe). Built on Google's official JavaScript SEO documentation and Sitebulb's free JavaScript SEO training. When you quote or share these resources, credit them. Sample data and examples in the references are fictional and illustrative, not real audit results.

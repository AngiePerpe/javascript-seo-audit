# JavaScript SEO Audit

Created by Angie Perperidou ([@AngiePerpe](https://github.com/AngiePerpe)). A guided audit skill for JavaScript-heavy websites, with 30 checks, evidence-based findings, developer tickets, and an audit workbook.

## What it does

- Guides comparisons between initial HTML, browser DOM, and Google's test rendering.
- Covers rendering, indexing signals, links, content, media, structured data, international signals, performance, and crawl QA.
- Separates confirmed defects from investigations and supports retesting after fixes.
- Includes a Python helper for an initial-HTML first pass.

## Companion checklist

This skill is the guided companion to the **JavaScript SEO Audit Manual, 2027 Edition**. It helps you work through the checklist, understand each check, record evidence, prioritize findings, and prepare developer tickets.

Use it alongside the [Google Sheets checklist](https://docs.google.com/spreadsheets/d/1sPs0p3r5vASQkK__fbLvKV1ECod-VUxj/edit). An Excel copy is included in the skill package. Make your own copy before recording audit results; the skill does not automatically sync changes between the online checklist and the bundled workbook.

## Contents

`SKILL.md` is the skill entry point. The folder also includes six reference guides, `scripts/quick_check.py`, and `assets/JavaScript_SEO_Audit_Manual_2027_Edition.xlsx`.

## Use the skill

Use an assistant that supports folder-based skills with a SKILL.md entry point. Install the entire `javascript-seo-audit` folder using that assistant's supported installation process; keep its references, script, and assets together. Importing .skill packages depends on the assistant. The .skill download is a ZIP archive with a different extension.

Example requests:

- “Use javascript-seo-audit to audit my site. Start with the homepage and one product page.”
- “Compare these initial and rendered HTML samples and write a developer ticket for confirmed problems.”
- “Help me retest the canonical fix without treating a live test as proof of indexing.”

Search Console checks require verified access. Without web or browser access, the skill can guide manual tests. Copy the workbook before recording findings.

## Run the optional helper

Python 3 is required; the script uses only the standard library. From the repository directory:

```sh
python javascript-seo-audit/scripts/quick_check.py --json https://example.com/
```

On systems where Python is named python3, use that command instead. Supply explicit HTTPS URLs. Only test sites you are authorized to assess. The helper sends requests to supplied URLs, redirect destinations, and robots.txt; it does not run JavaScript or access Search Console. Avoid putting credentials or private tokens in URLs or shared reports.

Flags are prompts for verification, not confirmed SEO defects. Rendering checks still need the relevant tools or user-provided evidence. No result guarantees indexing or traffic.

## Helper limitations

The initial-HTML helper uses approximate robots.txt parsing. Cross-origin resource rules are listed as unchecked; unavailable robots.txt data is not proof of crawl permission. The script does not check every indexing directive, run JavaScript, or validate a Google-selected canonical. Use the guided checklist to verify signals.

## Credits and reuse

Based on the JavaScript SEO Audit Manual 2027 Edition by Angie Perperidou (AngiePerpe). Supporting sources are listed in `references/sources.md`. Google and Sitebulb are credited sources; this project does not claim their endorsement.

The original code, skill instructions, reference text, and included workbook are provided under the [MIT License](LICENSE). You may use, modify, redistribute, and sell copies, including commercially, provided you retain the copyright and license notice. Linked third-party resources are not relicensed and remain subject to their own terms.

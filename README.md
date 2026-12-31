# JavaScript SEO Audit Manual + AI Skill

A free, practical JavaScript SEO resource by **Angie Perperidou**.

The manual contains 30 audit checks, step-by-step instructions, a glossary, tools and resources, a findings tracker and developer handoff guidance. The companion Skill helps you work through the audit and, where supported, generate reports.

## Get the latest version

- [Download the updated Skill ZIP (V3)](downloads/javascript-seo-audit-v3.zip)
- [Download the updated .skill package (V3)](downloads/javascript-seo-audit-v3.skill)
- [Download the revised Excel Audit Manual (V3, no Google Drive links)](javascript-seo-audit/assets/JavaScript_SEO_Audit_Manual_2027_v3_No_Drive_Links.xlsx)
- [Read the Skill instructions](javascript-seo-audit/SKILL.md)

**Two ways to use it:**

**Mode 1: Workbook + guided audit.** Download the manual and use the Skill to learn each check, test pages and record evidence yourself.

**Mode 2: AI-assisted audit + reports.** Give the Skill representative URLs and any available Search Console evidence, Screaming Frog or Sitebulb crawl exports. It runs checks supported by the actual environment and can create an Excel results workbook, a standalone HTML report, and developer tickets from evidence-backed findings.

Checks that cannot be completed stay **Needs review** or **Pending**. The Skill never promises full browser automation, Google indexing access, or a full audit without evidence.

## Install in Claude

1. Download the [Skill ZIP (V3)](downloads/javascript-seo-audit-v3.zip).
2. In a Claude environment that supports custom Skills, use its Skills upload setting to install the ZIP.
3. Enable file creation/code execution if offered and if you want downloadable reports.
4. Ask: **Use the JavaScript SEO Audit Skill to audit my website. Help me choose 4–5 representative URLs and ask what crawl or Search Console data I have.**

Claude's available settings and tools depend on your plan and environment. Pasting this repository URL into a chat does **not** guarantee automatic installation.

## Install in Codex

Install the `javascript-seo-audit` folder, including its `SKILL.md`, `references`, `scripts`, and `assets`, through your supported Codex skill workflow. The ZIP contains the same files.

## What the outputs include

- **Excel results:** 30 checks with status, URLs, test method, evidence, coverage limits and confirmed findings.
- **HTML report:** a standalone manager/client presentation with coverage, findings, an Excel download and copy-ready ticket buttons.
- **Developer tickets:** confirmed issues with affected URLs, evidence, expected results and acceptance criteria.

The output generator is in [scripts/generate_reports.py](javascript-seo-audit/scripts/generate_reports.py). It produces reports from an audit JSON. It **does not** crawl websites or verify a finding by itself.

## Technical limitations

Initial HTML is not the same as the browser DOM or Google's rendered page. A JavaScript difference is not automatically an SEO defect. A successful live test does not guarantee indexing. The tool should say which checks ran, which did not, and why.

You do not need to know how to code for Mode 1. In Mode 2, automation depends on access to suitable tools and your approval to use them.

The V3 workbook and Skill packages contain no Google Drive links. Earlier files remain available in GitHub as prior versions.

## Previous versions

The earlier repository snapshot is retained in the [archive branch](https://github.com/AngiePerpe/javascript-seo-audit/tree/archive/pre-final-2026-12-31).

## Credits and sources

Created by [Angie Perperidou](https://www.linkedin.com/in/angieperpe/). Find practical marketing guides at [What Works in Marketing](https://angieperpe.substack.com/).

Technical references include [Google Search Central](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics). See [full sources](javascript-seo-audit/references/sources.md) and the [developer ticket template](javascript-seo-audit/references/developer-ticket-template.md).

Released under the [MIT License](LICENSE). Third-party resources remain subject to their own terms.

# JavaScript SEO Developer Ticket Template

Created by Angie Perperidou. Use this original template to turn a **confirmed** JavaScript SEO issue into a developer ticket.

> Use evidence from the audit. Do not copy fictional examples as if they were real findings.

## Ticket title
DEFECT - SEO - [Check ID]: [Issue in plain English]

**Priority:** [Critical / High / Medium / Low]  
**Affected URLs:** [Exact URL examples, page type, affected templates]  
**Audit check:** [A01–A30]  
**Owner:** [Team or person]  
**Status:** TO DO

## Problem
[Describe what currently happens, without guessing at the technical cause.]

## Evidence
- Test date: [YYYY-MM-DD]
- Tool: [Chrome DevTools / Google Search Console / Screaming Frog / Sitebulb]
- Initial HTML result: [What you observed]
- Rendered page or Google test result: [What you observed, if tested]
- Screenshot, export, or test reference: [Evidence link or attachment]

## Why it matters
[Explain the potential effect on crawlable links, content, indexability, structured data or users. Do not promise traffic impact.]

## Expected result
[Describe the correct observable behavior.]

## Acceptance criteria
- [Measurable result for the affected page]
- [Result verified on multiple URLs using the same template]
- [Verified with the appropriate browser, crawler or Google tool]

## Reproduction steps
1. Open [URL].
2. Use [tool and setting].
3. [Action or inspection].
4. Compare [what was observed] with [expected result].

## Retest notes
- Staging check: [date, outcome, evidence]
- Production check: [date, outcome, evidence]
- Follow-up crawl or Google test: [date, result, limitations]

## Example — fictional
**Ticket:** DEFECT - SEO - A13: Product cards lack crawlable links

**Affected URLs:** Product category pages, including [sample URL].

**Problem:** In the rendered DOM, product cards use clickable elements without `<a href>` links. Browser navigation may work, but the destination URLs are not exposed as standard crawlable links.

**Expected result:** Product cards expose valid HTML `<a href>` links to their product pages.

**Acceptance criteria:** In a sample of 10 product cards across representative category pages, each has an accessible, valid destination URL. Repeat a crawl after the fix.

**Evidence needed:** Relevant DOM screenshots and HTML/crawler output from the actual website. This example does not claim that any real site has this problem.

See [JavaScript SEO audit checklist](https://github.com/AngiePerpe/javascript-seo-audit/blob/main/javascript-seo-audit/references/checklist.md) for all 30 checks.

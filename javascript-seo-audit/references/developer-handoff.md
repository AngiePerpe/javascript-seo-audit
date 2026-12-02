# Developer handoff guide

Turn audit findings into clear development tickets. Show evidence and expected outcomes, not just SEO jargon.

## What each ticket part should contain

### Ticket title
- **What to write:** Name the SEO problem, affected page type, and observable impact.
- **Example:** Product listing links missing href after JavaScript rendering

### Affected URLs and scope
- **What to write:** Include examples and say whether issue is sitewide or limited to one template.
- **Example:** 12 category templates. Include  3 sample URLs

### Current behavior
- **What to write:** Write what your test actually showed, avoiding guesses about cause.
- **Example:** Product links render as clickable divs without an href.

### Expected behavior
- **What to write:** State what a successful user/crawler result looks like.
- **Example:** Product card uses a stable <a href> link to a product URL.

### Reproduction steps
- **What to write:** List tool, device, page, action and exact evidence.
- **Example:** 1. Open URL. 2. Inspect Elements. 3. Search for product card. 4. Verify href.

### Why it matters
- **What to write:** Connect the issue to discoverability, indexing, content or user experience.
- **Example:** Crawlers may fail to discover product URLs from category pages.

### Suggested fix
- **What to write:** Offer an outcome, not a code prescription, unless agreed with developers.
- **Example:** Ensure each card exposes a real anchor and destination URL.

### Acceptance criteria
- **What to write:** Make the retest objective and measurable.
- **Example:** All 10 sampled cards have usable href values in the rendered DOM.

### Validation / deployment
- **What to write:** Retest on staging and production, then check Google tools as needed.
- **Example:** Run crawl again and compare link counts after release.

### Priority logic
- **What to write:** Critical: important pages inaccessible. High: key signals affected. Medium: partial/templates. Low: refinement.
- **Example:** Adjust based on impact, extent and business importance.

## Ticket template

Use this structure for a ticket. Pick the type first: **Defect** (a confirmed problem), **Investigation** (you need to find out whether something is a problem) or **Story** (a new capability). Fill every field, delete the prompts before sending. See `ticket-examples.md` for two filled-in examples.

```
Title: <SEO problem + affected page type + observable impact>

Type and priority:
Type: <Defect / Investigation>
Priority: <Critical / High / Medium / Low, or "Needs review" for an investigation>

Affected URLs:
- Example: <one URL per affected template>
- Affected area: <page type or feature>
- Scope: <sitewide / one template / N templates>

Issue description:
<The problem in plain language and why search engines care.>

Actual behavior:
<What the test showed. Include code, headers or a screenshot description. No guesses about cause.>

Expected behavior:
<What success looks like for a user and a crawler.>

Potential SEO impact:
<Connect to discoverability, indexing, content or user experience. Signals are not guarantees: say what is confirmed and what still needs checking.>

Steps to reproduce:
1. <Tool, device, page>
2. <Action>
3. <Exact evidence to look for>

Evidence:
<Screenshot or test link, with URL, date and the tool used.>

Acceptance criteria:
- <Objective, pass or fail statements anyone can verify.>

References:
- <Google documentation or related tickets>
```

## Example ticket from the manual

The workbook links an example ticket document: https://docs.google.com/document/d/1JyPbl_tfeoyemJ8zZW3uy3JR9u7Lta92/edit?usp=sharing

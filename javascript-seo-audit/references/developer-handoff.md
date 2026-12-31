# Developer ticket fields

- **Ticket title:** Name the SEO problem, affected page type, and observable impact. Example: Product listing links missing href after JavaScript rendering
- **Affected URLs and scope:** Include examples and say whether issue is sitewide or limited to one template. Example: 12 category templates. Include  3 sample URLs
- **Current behavior:** Write what your test actually showed, avoiding guesses about cause. Example: Product links render as clickable divs without an href.
- **Expected behavior:** State what a successful user/crawler result looks like. Example: Product card uses a stable <a href> link to a product URL.
- **Reproduction steps:** List tool, device, page, action and exact evidence. Example: 1. Open URL. 2. Inspect Elements. 3. Search for product card. 4. Verify href.
- **Why it matters:** Connect the issue to discoverability, indexing, content or user experience. Example: Crawlers may fail to discover product URLs from category pages.
- **Suggested fix:** Offer an outcome, not a code prescription, unless agreed with developers. Example: Ensure each card exposes a real anchor and destination URL.
- **Acceptance criteria:** Make the retest objective and measurable. Example: All 10 sampled cards have usable href values in the rendered DOM.
- **Validation / deployment:** Retest on staging and production, then check Google tools as needed. Example: Run crawl again and compare link counts after release.
- **Priority logic:** Critical: important pages inaccessible. High: key signals affected. Medium: partial/templates. Low: refinement. Example: Adjust based on impact, extent and business importance.
- **Original Resource:** Developer ticket example form Gray Dot Co Example: https://docs.google.com/document/d/12cdj9j14j1cPNd9_otDMpspX7oFzJMcuqKrI0x07aB4/edit?usp=sharing 
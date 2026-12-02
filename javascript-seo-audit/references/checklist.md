# Audit checklist (30 checks)

Work through the checks in order. Each check has a stable ID (A01 to A30) so findings can point back to it. Examples show what to look for, they are not results from the user's site.

## Contents

- Preparation: A01 to A02
- Rendering: A03 to A06
- Indexing: A07 to A12
- Links: A13 to A15
- Content: A16 to A19
- Media: A20 to A21
- Structured data: A22
- International: A23
- Performance: A24 to A25
- Crawl QA: A26 to A30


## Preparation

### A01: Identify the framework and rendering approach
- **Potential SEO impact if broken:** Low
- **How to test:** Open Wappalyzer or BuiltWith. Ask developers whether the URL uses SSR, SSG, CSR, hybrid rendering or another method.
- **Pass criteria:** Record the framework and how the sample page is delivered.
- **Example / common mistake:** React does not mean every page uses client-side rendering.
- **Tools:** Wappalyzer, BuiltWith

### A02: Choose representative URL types
- **Potential SEO impact if broken:** High
- **How to test:** Sample homepage, category/service, product, article, filtered, pagination and error pages as relevant.
- **Pass criteria:** At least one public URL for every important template.
- **Example / common mistake:** A shop may need product, category, variant and pagination URLs.
- **Tools:** Google Search Console, Sitebulb


## Rendering

### A03: Compare initial HTML with rendered DOM
- **Potential SEO impact if broken:** High
- **How to test:** Open view-source:URL, then Chrome DevTools → Elements. Search both views for unique important text and links. Use View Rendered Source to compare the original and rendered HTML. Use NoJS Side-by-Side to compare the page with JavaScript enabled and disabled.
- **Pass criteria:** Important text and internal links appear in the rendered HTML and are accessible to Google.
- **Example / common mistake:** A product description absent from source but present in the rendered DOM is a finding to verify, not an automatic failure.
- **Tools:** Chrome DevTools, View Rendered Source, NoJS Side-by-Side

### A04: Check Google test rendering
- **Potential SEO impact if broken:** High
- **How to test:** Use Search Console URL Inspection > Test Live URL (if verified), or Rich Results Test. Inspect HTML and screenshot. compare with browser.
- **Pass criteria:** Google's test shows critical content, navigation and metadata.
- **Example / common mistake:** Browser DOM and Google's rendering are not guaranteed to match.
- **Tools:** Google Search Console, Google Rich Results Test

### A05: Look for failed requests and JS errors
- **Potential SEO impact if broken:** High
- **How to test:** Open the page in Chrome and press F12. In Console, reload the page and look for JavaScript errors. Then open Network, reload again and check JS and Fetch/XHR for failed requests. Check whether any errors prevent important content or links from loading.  / Extended how-to guide is in the TOOLS & LEARNING tab (Chrome DevTools: Network Panel)
- **Pass criteria:** No failures that prevent important content or links from loading.
- **Example / common mistake:** A failed price API might leave the main product page blank.
- **Tools:** Chrome DevTools, Chrome DevTools: Network Panel

### A06: Check essential content does not require interactions
- **Potential SEO impact if broken:** High
- **How to test:** Review content hidden behind clicking, scrolling, tabs and accordions. Test whether relevant content enters DOM without interaction.
- **Pass criteria:** Important crawlable content is available without clicks or gestures.
- **Example / common mistake:** Google Search does not click "Load more" buttons.
- **Tools:** Chrome DevTools, Google Search Console


## Indexing

### A07: Check live index directives
- **Potential SEO impact if broken:** Critical
- **How to test:** Compare HTTP headers, initial HTML and rendered DOM for robots directives such as noindex/nofollow.
- **Pass criteria:** Pages that should appear in Google Search have no noindex directive in their HTML or HTTP headers.
- **Example / common mistake:** If a page initially has a noindex directive, removing it with JavaScript is not a reliable fix. Google may not run the JavaScript, so the page could remain excluded from search results.
- **Tools:** Chrome DevTools, Google Search Console

### A08: Check canonical URLs
- **Potential SEO impact if broken:** High
- **How to test:** Open the page and press Ctrl + U to view the original HTML. Search for rel="canonical" and check which URL it points to. Then open Chrome DevTools → Elements and search for the same tag. Check whether JavaScript changes or removes it. Finally, use Google Search Console → URL Inspection to compare the user-declared canonical with Google's selected canonical.
- **Pass criteria:** Stable, valid canonical URLs aligned with intended indexing.
- **Example / common mistake:** A category URL must not unexpectedly canonicalize to the homepage.
- **Tools:** Chrome DevTools, Google Search Console, Sitebulb

### A09: Check status codes and error pages
- **Potential SEO impact if broken:** Critical
- **How to test:** Inspect network response codes for indexable URLs, missing URLs and soft error states.
- **Pass criteria:** Valid pages return the correct HTTP status. Pages that no longer exist return 404 or 410 when appropriate.
- **Example / common mistake:** A "Page not found" message delivered with HTTP 200 may confuse indexing.
- **Tools:** Chrome DevTools: Network Panel, Screaming Frog SEO Spider, Google Search Console

### A10: Check redirect behavior
- **Potential SEO impact if broken:** High
- **How to test:** Check whether URLs redirect to the correct pages. Look for unnecessary redirects and test links that use JavaScript to navigate. Where a page has moved, check whether it uses an appropriate HTTP redirect, such as 301 or 302.
- **Pass criteria:** Redirects consistently lead to the intended URL. Avoid JS-only redirects for key migrations.
- **Example / common mistake:** A product page redirects visitors to a new URL using JavaScript, but the redirect does not work correctly when Google renders the page.
- **Tools:** Chrome DevTools: Network Panel, Screaming Frog SEO Spider

### A11: Check robots.txt access to critical assets
- **Potential SEO impact if broken:** Critical
- **How to test:** Review robots.txt and test whether important JavaScript and CSS resources are crawlable.
- **Pass criteria:** Required page-rendering resources are not unintentionally blocked.
- **Example / common mistake:** Google cannot see a product description because robots.txt blocks the JavaScript file needed to display it.
- **Tools:** Google Search Console, Chrome DevTools

### A12: Check unwanted URL variants
- **Potential SEO impact if broken:** Medium
- **How to test:** Inspect URL parameters, search/filter routes, duplicates and index coverage samples.
- **Pass criteria:** Useful pages are discoverable. Unwanted duplicates are controlled appropriately.
- **Example / common mistake:** Google indexes multiple versions of a category page that show the same products in a different order.
- **Tools:** Google Search Console, Sitebulb


## Links

### A13: Check crawlable internal links
- **Potential SEO impact if broken:** Critical
- **How to test:** Inspect main navigation, footer and content links. Verify anchor elements with href values leading to real URLs.
- **Pass criteria:** Important pages linked by real <a href> links.
- **Example / common mistake:** A clickable div with only an onClick handler may be difficult to discover.
- **Tools:** Chrome DevTools, Sitebulb

### A14: Check client-side routing uses distinct URLs
- **Potential SEO impact if broken:** High
- **How to test:** Navigate across pages and inspect address bar and URL behavior. Open destinations in new tabs.
- **Pass criteria:** Each indexable view has a stable, shareable URL.
- **Example / common mistake:** Avoid relying on #/fragment URLs for distinct indexable pages.  / Google may not discover separate pages using URLs like example.com/#/shoes.
- **Tools:** Chrome DevTools, Screaming Frog SEO Spider

### A15: Check pagination and infinite scroll
- **Potential SEO impact if broken:** High
- **How to test:** Review listing pages and whether subsequent content has unique URLs and crawlable links.
- **Pass criteria:** Google can find every important page without scrolling or pressing a button.
- **Example / common mistake:** A product category uses a Load More button, but Google cannot find the additional products because there are no crawlable links to the next pages, such as ?page=2.
- **Tools:** Chrome DevTools, Screaming Frog SEO Spider


## Content

### A16: Check titles and meta descriptions
- **Potential SEO impact if broken:** High
- **How to test:** Compare <title> and description values before and after rendering on multiple URL types.
- **Pass criteria:** Important pages have relevant, unique title tags. Meta descriptions, when provided, accurately describe the page and are not incorrectly changed by JavaScript.
- **Example / common mistake:** A generic title may be replaced too late or not at all.
- **Tools:** Chrome DevTools, Screaming Frog SEO Spider

### A17: Check headings and core body copy
- **Potential SEO impact if broken:** High
- **How to test:** Confirm key H1, section headings and unique content load in Google rendering test.
- **Pass criteria:** Core content is readable and relevant in rendered HTML.
- **Example / common mistake:** A page showing only a loading spinner needs investigation.
- **Tools:** Google Search Console, Chrome DevTools

### A18: Check for unintended content changes
- **Potential SEO impact if broken:** High
- **How to test:** Reload pages. inspect variations in title, canonical, main content and language.
- **Pass criteria:** Key SEO elements stay correct and stable across loads.
- **Example / common mistake:** A random default title on every second load is a problem.
- **Tools:** Chrome DevTools, Sitebulb

### A19: Check duplicate and thin page states
- **Potential SEO impact if broken:** Medium
- **How to test:** Compare templates and look for empty default states or repeated placeholder copy.
- **Pass criteria:** Important URLs provide meaningful unique content.
- **Example / common mistake:** A product page that sometimes returns only a skeleton may be classified as low-quality.
- **Tools:** Sitebulb, Google Search Console


## Media

### A20: Check important image URLs and alt text
- **Potential SEO impact if broken:** Medium
- **How to test:** Inspect rendered <img> elements for real src URLs, descriptive alt where appropriate and accessible image files.
- **Pass criteria:** Important images load without user-only interactions.
- **Example / common mistake:** A main product photo should have a usable src in rendered HTML.
- **Tools:** Chrome DevTools, Google Search Console

### A21: Test lazy loading
- **Potential SEO impact if broken:** High
- **How to test:** Test below-the-fold content and images with Google's rendering tools. Check whether they load as they approach viewport.
- **Pass criteria:** Important content and images load when they become visible, without requiring users to click or scroll to trigger loading. Google can access them in its rendered HTML.
- **Example / common mistake:** A product page uses lazy loading for its images. The images appear when visitors scroll, but they are missing from Google's rendered HTML.
- **Tools:** Google Search Console, Google Rich Results Test


## Structured data

### A22: Validate rendered structured data
- **Potential SEO impact if broken:** Medium
- **How to test:** Use Rich Results Test and inspect generated JSON-LD for supported types and accurate values.
- **Pass criteria:** Structured data is present in rendered page and follows eligibility guidelines.
- **Example / common mistake:** Product schema generated via JS can work, but test updated price and stock fields.
- **Tools:** Google Rich Results Test


## International

### A23: Check hreflang (where relevant)
- **Potential SEO impact if broken:** Medium
- **How to test:** Compare hreflang in source/rendered HTML, reciprocity and correct language-region URLs.
- **Pass criteria:** International alternates link to valid equivalent pages.
- **Example / common mistake:** English page links to Greek version and vice versa.
- **Tools:** Screaming Frog SEO Spider, Chrome DevTools


## Performance

### A24: Check Core Web Vitals and JS impact
- **Potential SEO impact if broken:** High
- **How to test:** Run PageSpeed Insights and examine field data where available. Identify long tasks, script cost and render-blocking behavior.
- **Pass criteria:** Core Web Vitals meet Google's recommended thresholds, where field data is available. LCP is 2.5 seconds or less, INP is 200 milliseconds or less and CLS is 0.1 or less.
- **Example / common mistake:** Heavy JavaScript delays the main content from appearing or makes the page slow to respond when visitors click. / Check field data separately for mobile and desktop. Google's recommended thresholds apply to the 75th percentile of real user visits
- **Tools:** PageSpeed Insights, Chrome DevTools

### A25: Review unused JS carefully
- **Potential SEO impact if broken:** Low
- **How to test:** Use Chrome DevTools: Coverage or crawler reports to identify possible opportunities, then discuss with developers.
- **Pass criteria:** Potentially unused code is validated across routes/states before removal.
- **Example / common mistake:** Code not used on one audited page may be needed after a click or elsewhere.
- **Tools:** Chrome DevTools: Coverage, Sitebulb


## Crawl QA

### A26: Crawl with and without JavaScript rendering
- **Potential SEO impact if broken:** High
- **How to test:** Run crawl settings that compare initial HTML and rendered output. check significant changes in URLs and fields.
- **Pass criteria:** Explain major differences. focus on material missing or conflicting SEO signals.
- **Example / common mistake:** A large rendering difference is a clue, not itself a defect.
- **Tools:** Sitebulb, Screaming Frog SEO Spider

### A27: Confirm Google can access public content
- **Potential SEO impact if broken:** High
- **How to test:** Check whether essential page data requires login, cookies, permissions or stored session state.
- **Pass criteria:** Public SEO content loads on a fresh visit without a logged-in session.
- **Example / common mistake:** A product listing should not depend on localStorage from a prior visit.
- **Tools:** Chrome DevTools, Google Search Console

### A28: Look at indexed evidence
- **Potential SEO impact if broken:** High
- **How to test:** Use GSC indexing reports and selected URL inspections to validate whether problems affect real pages.
- **Pass criteria:** Separate live test observations from last crawled or indexed evidence.
- **Example / common mistake:** A successful live test does not prove a URL is indexed.
- **Tools:** Google Search Console

### A29: Test key pages on mobile
- **Potential SEO impact if broken:** Medium
- **How to test:** Run the same core checks with a mobile viewport and inspect layout/hidden content.
- **Pass criteria:** Mobile experience reliably exposes primary content and links.
- **Example / common mistake:** A desktop menu may work while the mobile menu hides important links.
- **Tools:** Chrome DevTools

### A30: Retest after a fix
- **Potential SEO impact if broken:** High
- **How to test:** Capture the corrected live URL, page response, Google test rendering and crawl comparison.
- **Pass criteria:** The reported issue is fixed on all affected templates, not one example alone.
- **Example / common mistake:** Retest product templates after correcting a shared component.
- **Tools:** Chrome DevTools, Google Search Console, Sitebulb

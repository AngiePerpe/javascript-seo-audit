# JavaScript SEO audit checklist

This is the teaching checklist. Status must be supported by evidence.


## A01 · Identify the framework and rendering approach

Stage: Preparation

How to test: Open Wappalyzer or BuiltWith to identify likely technologies. Check the initial HTML for key content. Ask a developer to confirm SSR, SSG, CSR or hybrid rendering only if the approach is still unclear. A tool cannot prove the rendering method from a framework name alone.

Pass criteria: Record the framework and how the sample page is delivered.

Example: React does not mean every page uses client-side rendering.

Potential impact: Low

Tools: Wappalyzer, BuiltWith


## A02 · Choose representative URL types

Stage: Preparation

How to test: Sample homepage, category/service, product, article, filtered, pagination and error pages as relevant.

Pass criteria: At least one public URL for every important template.

Example: A shop may need product, category, variant and pagination URLs.

Potential impact: High

Tools: Google Search Console, Sitebulb


## A03 · Compare initial HTML with rendered DOM

Stage: Rendering

How to test: Open view-source:URL, then Chrome DevTools → Elements. Compare important text and links in both. Use View Rendered Source for a side-by-side comparison and NoJS Side-by-Side to compare with JavaScript off. Also note text in <noscript> because it may appear in initial HTML but not the rendered DOM. Differences are clues, not automatic SEO problems.

Pass criteria: Important text and internal links appear in the rendered HTML and are accessible to Google.

Example: A product description absent from source but present in the rendered DOM is a finding to verify, not an automatic failure.

Potential impact: High

Tools: Chrome DevTools, View Rendered Source, NoJS Side-by-Side


## A04 · Check Google test rendering

Stage: Rendering

How to test: Use Search Console URL Inspection → Test Live URL (if verified), or Rich Results Test. Inspect the tested HTML and screenshot. Compare the results with your browser. The live test does not prove a page is indexed.

Pass criteria: Google's test shows critical content, navigation and metadata.

Example: Browser DOM and Google's rendering are not guaranteed to match.

Potential impact: High

Tools: Google Search Console, Google Rich Results Test


## A05 · Look for failed requests and JS errors

Stage: Rendering

How to test: Open the page in Chrome and press F12. Check Console errors, then reload under Network → JS and Fetch/XHR. For each failed request, look for a related Console error and check whether important content, links or video functionality are affected. Record the request URL, status and visible impact. See Chrome DevTools: Network Panel in TOOLS & RESOURCES.

Pass criteria: No failures that prevent important content or links from loading.

Example: A failed price API might leave the main product page blank.

Potential impact: High

Tools: Chrome DevTools, Chrome DevTools: Network Panel


## A06 · Check essential content does not require interactions

Stage: Rendering

How to test: Test tabs, accordions, menus, Load More buttons and scroll-triggered content in a real browser when browser interaction is available. Compare the DOM before and after each action. If you cannot actually click, hover or scroll, record Needs review and give the user exact manual steps.

Pass criteria: Important SEO content and crawlable links can be reached by Google's renderer without requiring clicks, hover or other user actions.

Example: Google Search does not click "Load more" buttons.

Potential impact: High

Tools: Chrome DevTools, Google Search Console


## A07 · Check live index directives

Stage: Indexing

How to test: Compare HTTP headers, initial HTML and rendered DOM for robots directives such as noindex/nofollow.

Pass criteria: Pages that should appear in Google Search have no noindex directive in their HTML or HTTP headers.

Example: If a page initially has a noindex directive, removing it with JavaScript is not a reliable fix. Google may not run the JavaScript, so the page could remain excluded from search results.

Potential impact: Critical

Tools: Chrome DevTools, Google Search Console


## A08 · Check canonical URLs

Stage: Indexing

How to test: Open the page and press Ctrl + U to view the original HTML. Search for rel="canonical" and check which URL it points to. Then open Chrome DevTools → Elements and search for the same tag. Check whether JavaScript changes or removes it. Finally, use Google Search Console → URL Inspection to compare the user-declared canonical with Google's selected canonical.

Pass criteria: Stable, valid canonical URLs aligned with intended indexing.

Example: A category URL must not unexpectedly canonicalize to the homepage.

Potential impact: High

Tools: Chrome DevTools, Google Search Console, Sitebulb


## A09 · Check status codes and error pages

Stage: Indexing

How to test: Inspect network response codes for indexable URLs, missing URLs and soft error states.

Pass criteria: Valid pages return the correct HTTP status. Pages that no longer exist return 404 or 410 when appropriate.

Example: A "Page not found" message delivered with HTTP 200 may confuse indexing.

Potential impact: Critical

Tools: Chrome DevTools: Network Panel, Screaming Frog SEO Spider, Google Search Console


## A10 · Check redirect behavior

Stage: Indexing

How to test: Check whether URLs redirect to the correct pages. Look for unnecessary redirects and test links that use JavaScript to navigate. Where a page has moved, check whether it uses an appropriate HTTP redirect, such as 301 or 302.

Pass criteria: Redirects consistently lead to the intended URL. Avoid JS-only redirects for key migrations.

Example: A product page redirects visitors to a new URL using JavaScript, but the redirect does not work correctly when Google renders the page.

Potential impact: High

Tools: Chrome DevTools: Network Panel, Screaming Frog SEO Spider


## A11 · Check robots.txt access to critical assets

Stage: Indexing

How to test: Review robots.txt and test whether important JavaScript and CSS resources are crawlable.

Pass criteria: Required page-rendering resources are not unintentionally blocked.

Example: Google cannot see a product description because robots.txt blocks the JavaScript file needed to display it.

Potential impact: Critical

Tools: Google Search Console, Chrome DevTools


## A12 · Check unwanted URL variants

Stage: Indexing

How to test: Inspect URL parameters, search/filter routes, duplicates and index coverage samples.

Pass criteria: Useful pages are discoverable. Unwanted duplicates are controlled appropriately.

Example: Google indexes multiple versions of a category page that show the same products in a different order.

Potential impact: Medium

Tools: Google Search Console, Sitebulb


## A13 · Check crawlable internal links

Stage: Links

How to test: Inspect main navigation, footer and content links. Verify anchor elements with href values leading to real URLs.

Pass criteria: Important pages linked by real <a href> links.

Example: A clickable div with only an onClick handler may be difficult to discover.

Potential impact: Critical

Tools: Chrome DevTools, Sitebulb


## A14 · Check client-side routing uses distinct URLs

Stage: Links

How to test: Navigate across pages and inspect address bar and URL behavior. Open destinations in new tabs.

Pass criteria: Each indexable view has a stable, shareable URL.

Example: Avoid relying on #/fragment URLs for distinct indexable pages. 
Google may not discover separate pages using URLs like example.com/#/shoes.

Potential impact: High

Tools: Chrome DevTools, Screaming Frog SEO Spider


## A15 · Check pagination and infinite scroll

Stage: Links

How to test: Review listing pages and whether subsequent content has unique URLs and crawlable links.

Pass criteria: Google can find every important page without scrolling or pressing a button.

Example: A product category uses a Load More button, but Google cannot find the additional products because there are no crawlable links to the next pages, such as ?page=2.

Potential impact: High

Tools: Chrome DevTools, Screaming Frog SEO Spider


## A16 · Check titles and meta descriptions

Stage: Content

How to test: Compare <title> and description values before and after rendering on multiple URL types.

Pass criteria: Important pages have relevant, unique title tags. Meta descriptions, when provided, accurately describe the page and are not incorrectly changed by JavaScript.

Example: A generic title may be replaced too late or not at all.

Potential impact: High

Tools: Chrome DevTools, Screaming Frog SEO Spider


## A17 · Check headings and core body copy

Stage: Content

How to test: Confirm key H1, section headings and unique content load in Google rendering test.

Pass criteria: Core content is readable and relevant in rendered HTML.

Example: A page showing only a loading spinner needs investigation.

Potential impact: High

Tools: Google Search Console, Chrome DevTools


## A18 · Check for unintended content changes

Stage: Content

How to test: Reload pages. inspect variations in title, canonical, main content and language.

Pass criteria: Key SEO elements stay correct and stable across loads.

Example: A random default title on every second load is a problem.

Potential impact: High

Tools: Chrome DevTools, Sitebulb


## A19 · Check duplicate and thin page states

Stage: Content

How to test: Compare templates and look for empty default states or repeated placeholder copy.

Pass criteria: Important URLs provide meaningful unique content.

Example: A product page that sometimes returns only a skeleton may be classified as low-quality.

Potential impact: Medium

Tools: Sitebulb, Google Search Console


## A20 · Check important image URLs and alt text

Stage: Media

How to test: Inspect rendered <img> elements for real src URLs, descriptive alt where appropriate and accessible image files.

Pass criteria: Important images load without user-only interactions.

Example: A main product photo should have a usable src in rendered HTML.

Potential impact: Medium

Tools: Chrome DevTools, Google Search Console


## A21 · Test lazy loading

Stage: Media

How to test: Test below-the-fold content and images with Google's rendering tools. Check whether they load as they approach viewport.

Pass criteria: Relevant content loads without explicit scroll or click action from Google.

Example: A product page uses lazy loading for its images. The images appear when visitors scroll, but they are missing from Google's rendered HTML.

Potential impact: High

Tools: Google Search Console, Google Rich Results Test


## A22 · Validate rendered structured data

Stage: Structured data

How to test: Use Rich Results Test and inspect generated JSON-LD for supported types and accurate values.

Pass criteria: Structured data is present in rendered page and follows eligibility guidelines.

Example: Product schema generated via JS can work, but test updated price and stock fields.

Potential impact: Medium

Tools: Google Rich Results Test


## A23 · Check hreflang (where relevant)

Stage: International

How to test: Compare hreflang in source/rendered HTML, reciprocity and correct language-region URLs.

Pass criteria: International alternates link to valid equivalent pages.

Example: English page links to Greek version and vice versa.

Potential impact: Medium

Tools: Screaming Frog SEO Spider, Chrome DevTools


## A24 · Check Core Web Vitals and JS impact

Stage: Performance

How to test: Use PageSpeed Insights and check LCP, INP and CLS field data where available. Review lab data for JavaScript delays such as long tasks, script cost and render-blocking behavior. Assess mobile and desktop separately. Field thresholds use the 75th percentile of real visits.

Pass criteria: Core Web Vitals meet Google's recommended thresholds, where field data is available. LCP is 2.5 seconds or less, INP is 200 milliseconds or less and CLS is 0.1 or less.

Example: Heavy JavaScript delays the main content or interactions. Without field data, report lab findings as clues, not a Core Web Vitals Pass.

Potential impact: High

Tools: PageSpeed Insights, Chrome DevTools


## A25 · Review unused JS carefully

Stage: Performance

How to test: Use Chrome DevTools: Coverage or crawler reports to identify possible opportunities, then discuss findings with developers. Unused code in one test may be needed on another page or after an interaction.

Pass criteria: Potentially unused code is validated across routes/states before removal.

Example: A slider script loads on every page but only the homepage uses it. Confirm with developers before removing it elsewhere.

Potential impact: Low

Tools: Chrome DevTools: Coverage, Sitebulb


## A26 · Crawl with and without JavaScript rendering

Stage: Crawl QA

How to test: Crawl the same URLs twice with the same scope, once as HTML only and once with JavaScript rendering enabled. Compare word count, internal links, titles, canonicals, robots directives and status codes. Confirm the rendering setting for each crawl before comparing exports.

Pass criteria: Explain major differences. focus on material missing or conflicting SEO signals.

Example: A large rendering difference is a clue, not itself a defect.

Potential impact: High

Tools: Sitebulb, Screaming Frog SEO Spider


## A27 · Confirm Google can access public content

Stage: Crawl QA

How to test: Check whether essential page data requires login, cookies, permissions or stored session state.

Pass criteria: Public SEO content loads on a fresh visit without a logged-in session.

Example: A product listing should not depend on localStorage from a prior visit.

Potential impact: High

Tools: Chrome DevTools, Google Search Console


## A28 · Look at indexed evidence

Stage: Crawl QA

How to test: Use GSC indexing reports and selected URL inspections to validate whether problems affect real pages.

Pass criteria: Separate live test observations from last crawled or indexed evidence.

Example: A successful live test does not prove a URL is indexed.

Potential impact: High

Tools: Google Search Console


## A29 · Test key pages on mobile

Stage: Crawl QA

How to test: Run the same core checks with a mobile viewport and inspect layout/hidden content.

Pass criteria: Mobile experience reliably exposes primary content and links.

Example: A desktop menu may work while the mobile menu hides important links.

Potential impact: Medium

Tools: Chrome DevTools


## A30 · Retest after a fix

Stage: Crawl QA

How to test: Capture the corrected live URL, page response, Google test rendering and crawl comparison.

Pass criteria: The reported issue is fixed on all affected templates, not one example alone.

Example: Retest product templates after correcting a shared component.

Potential impact: High

Tools: Chrome DevTools, Google Search Console, Sitebulb

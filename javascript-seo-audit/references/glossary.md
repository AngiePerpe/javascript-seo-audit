# Plain-English glossary

Definitions describe common patterns. Exact behavior varies by framework and site configuration.

Use these definitions when the user asks what a term means, or when a term shows up in an explanation and the user may not know it.

## API (Application Programming Interface)
- **Meaning:** A way for a website to request or exchange information with another system.
- **How to check it:** Use Chrome DevTools → Network → Fetch/XHR to check whether important API requests succeed.
- **Example / caution:** A failed API request prevents product information from loading.

## Canonical URL
- **Meaning:** The URL Google considers the main version when multiple URLs contain duplicate or very similar content.
- **How to check it:** Check the canonical URL in the HTML and compare it with Google's selected canonical in Search Console.
- **Example / caution:** A canonical tag tells Google which URL you prefer, but Google may choose another.

## Cloaking
- **Meaning:** Showing substantially different content to search engines to manipulate results.
- **How to check it:** Distinguish legitimate rendering solutions from deceptive content.
- **Example / caution:** Different HTML alone does not establish cloaking.

## Core Web Vitals
- **Meaning:** Three metrics that measure loading speed (LCP), responsiveness (INP) and visual stability (CLS).
- **How to check it:** Use PageSpeed Insights to check these metrics and identify performance issues.
- **Example / caution:** Heavy JavaScript can slow down a page, but not every Core Web Vitals issue is caused by JavaScript.

## Crawlable link
- **Meaning:** A link Google can follow to discover another URL, usually an HTML <a> element with an href attribute.
- **How to check it:** Use Chrome DevTools → Elements to check that important links use an <a> element with a valid href.
- **Example / caution:** A Load More button displays additional products, but Google cannot find them because there are no crawlable links.

## Crawling
- **Meaning:** The process Google uses to find and access webpages.
- **How to check it:** Use Google Search Console to check whether Googlebot can access a URL.
- **Example / caution:** Google cannot access an important JavaScript file because robots.txt blocks it.

## CSR (client-side rendering)
- **Meaning:** Browser runs JS to build key content.
- **How to check it:** Check initial HTML vs rendered DOM.
- **Example / caution:** A React app may use CSR or SSR or both.

## DOM
- **Meaning:** The page structure constructed by the browser.
- **How to check it:** Inspect in DevTools > Elements.
- **Example / caution:** JS can add or remove text, links, or meta elements.

## Dynamic rendering
- **Meaning:** Serving crawler-focused rendered output as a workaround.
- **How to check it:** Google says this is a workaround, not a preferred long-term architecture.
- **Example / caution:** Prefer SSR, static rendering or hydration where appropriate.

## Hreflang
- **Meaning:** An HTML attribute that helps Google identify different language or regional versions of a page.
- **How to check it:** Check that hreflang URLs point to the correct language versions and reference each other.
- **Example / caution:** The English product page points to the wrong Greek page through hreflang.

## HTML tag / attribute / value
- **Meaning:** Elements and settings that make up HTML markup.
- **How to check it:** <a href='/shop'>Shop</a>: a is tag, href is attribute.
- **Example / caution:** The address is the attribute value. Shop is text.

## HTTP status code
- **Meaning:** A number returned by a server that shows the result of a request.
- **How to check it:** Use Chrome DevTools → Network to check status codes such as 200, 301, 404 and 500.
- **Example / caution:** A deleted product page displays an error message but returns status 200 instead of 404.

## Hybrid rendering
- **Meaning:** Different rendering strategies for different pages or sections.
- **How to check it:** Common in modern frameworks.
- **Example / caution:** Do not assume one rendering mode sitewide.

## Hydration
- **Meaning:** JS connects interactive behavior to existing HTML.
- **How to check it:** SSR pages often use hydration.
- **Example / caution:** Hydration errors can break interactions or change DOM.

## Indexing
- **Meaning:** The process of analyzing and storing information about a page so it can potentially appear in Google Search.
- **How to check it:** Use Google Search Console → URL Inspection to check whether a page is indexed.
- **Example / caution:** Google can access and render a product page, but that does not guarantee it will be indexed.

## Initial HTML / response HTML
- **Meaning:** HTML received from a server before browser scripts run.
- **How to check it:** View Source shows the response HTML, not the live DOM.
- **Example / caution:** A page may send only an app shell initially.

## Islands architecture
- **Meaning:** Load JavaScript only for selected interactive parts.
- **How to check it:** Can reduce JS shipped to a page.
- **Example / caution:** Exact implementation varies across frameworks.

## ISR (incremental static regeneration)
- **Meaning:** A strategy to refresh previously generated static pages.
- **How to check it:** Used in Next.js. similar ideas exist elsewhere.
- **Example / caution:** Not a universal name for all framework caching.

## JavaScript
- **Meaning:** A programming language websites use to add interactive features and load or change content.
- **How to check it:** Compare the initial HTML with the rendered HTML to see what JavaScript adds or changes.
- **Example / caution:** A product description appears only after JavaScript runs.

## Lazy loading
- **Meaning:** A method of loading images or content only when they are needed, often as users scroll.
- **How to check it:** Check whether important content loads without clicking and whether Google can see it in its rendered HTML.
- **Example / caution:** Product images load only after a user scrolls, but Google may not trigger the same loading behavior.

## Light DOM
- **Meaning:** Regular DOM children attached to an element.
- **How to check it:** Relevant for web components and slots.
- **Example / caution:** May display differently when projected into a slot.

## Noindex
- **Meaning:** A directive telling compliant crawlers not to index a page.
- **How to check it:** Inspect meta robots and X-Robots-Tag headers.
- **Example / caution:** Google may skip rendering pages with noindex in initial HTML.

## Pre-rendering
- **Meaning:** Generating a page's HTML before the browser runs JavaScript.
- **How to check it:** Check whether the initial HTML already contains the page's important content.
- **Example / caution:** Pre-rendered HTML can be generated during a website build or through another rendering process.

## Rendered HTML
- **Meaning:** The HTML after a browser or rendering system processes the page and runs JavaScript.
- **How to check it:** Compare initial HTML with rendered HTML using View Rendered Source. Use Google Search Console to inspect Google's test rendering.
- **Example / caution:** A product description is missing from initial HTML but appears in the rendered HTML.

## Rendering
- **Meaning:** The process of building a page by processing HTML, CSS and JavaScript.
- **How to check it:** Compare the initial HTML with the rendered HTML to see what JavaScript changes.
- **Example / caution:** Google can render JavaScript, but rendering a page does not guarantee indexing.

## Robots.txt
- **Meaning:** A file that tells search engine crawlers which parts of a website they can or cannot crawl.
- **How to check it:** Open example.com/robots.txt and check whether important pages or JavaScript files are blocked.
- **Example / caution:** Robots.txt blocks a JavaScript file needed to display product descriptions.

## Shadow DOM
- **Meaning:** Encapsulated DOM used in web components.
- **How to check it:** Check rendered HTML and search test tools.
- **Example / caution:** Google may flatten shadow and light DOM in rendering.

## Soft 404
- **Meaning:** A page that returns a successful HTTP response, such as 200, but Google identifies it as an error page or a page with no useful content.
- **How to check it:** Check the Page Indexing report in Google Search Console and inspect the page's HTTP status and content.
- **Example / caution:** A deleted product page displays "Product not found" but returns HTTP 200 instead of 404.

## SPA (single-page application)
- **Meaning:** Application navigates between views without full page reloads.
- **How to check it:** Test whether each indexable view has its own URL.
- **Example / caution:** An SPA can be SEO-friendly if implemented carefully.

## SSG (static site generation)
- **Meaning:** HTML is built ahead of time and served as files.
- **How to check it:** Often useful for stable public pages.
- **Example / caution:** Interactive features can still run with JS.

## SSR (server-side rendering)
- **Meaning:** The server generates the page's HTML before sending it to the browser.
- **How to check it:** Check whether important content is already present in the initial HTML.
- **Example / caution:** A product description can appear in the initial HTML without waiting for JavaScript to load it.

## Staging / production
- **Meaning:** Staging is a testing version of a website. Production is the live website visitors use.
- **How to check it:** Confirm whether you're auditing the staging or live website.
- **Example / caution:** A staging website may intentionally block indexing to keep test pages out of Google.

## Text node
- **Meaning:** A piece of text inside the page's DOM.
- **How to check it:** Inspect the DOM in Chrome DevTools to check whether important text exists.
- **Example / caution:** A product description can exist in the DOM but still be hidden from visitors.

## Virtual DOM
- **Meaning:** Framework's in-memory representation of UI state.
- **How to check it:** Common in some JS frameworks.
- **Example / caution:** Not the same as the final HTML seen by crawlers.

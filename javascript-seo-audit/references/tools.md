# Tools and learning resources

When in doubt, prefer Google's documentation for Google's crawling and rendering behavior.

## Google Search Console
- **Best for:** Google-specific live tests, index evidence and site reports
- **How to use it:** Open URL Inspection and enter a URL. Check the indexed version, then click Test Live URL to see how Google currently renders the page. Compare the HTML and screenshot.
- **Limitation:** Requires verified access. The live test does not guarantee that Google has indexed the same content.
- **Link:** https://search.google.com/search-console/about

## Google Rich Results Test
- **Best for:** Rendered HTML, rich result eligibility, markup checks
- **How to use it:** Enter a public URL. inspect rendered HTML and recognized structured data.
- **Limitation:** It is not a full indexability audit and does not prove indexing.
- **Link:** https://search.google.com/test/rich-results

## Chrome DevTools
- **Best for:** Compare browser DOM, inspect links, network and errors
- **How to use it:** View source for initial HTML. Use Elements for DOM, Network for responses, Console for errors.
- **Limitation:** Browser rendering is not Google's exact result.
- **Link:** https://developer.chrome.com/docs/devtools/

## Chrome DevTools: Network Panel
- **Best for:** Finding failed JavaScript files, API requests and other resources that may affect SEO.
- **How to use it:** Open the page in Chrome and press F12. Click Network and reload the page. Check the Status column for errors such as 404, 500 or (failed). Click a failed request to see its details. Check whether important content or links are missing because of the error.
- **Limitation:** Not every failed request is an SEO issue. Check whether it affects content, links or other elements Google needs to access.
- **Link:** https://developer.chrome.com/docs/devtools/network/

## Chrome DevTools: Coverage
- **Best for:** Spot potential unused CSS or JavaScript
- **How to use it:** Open Chrome DevTools → More tools → Coverage. Reload the page and look for JavaScript and CSS files with potentially unused code.
- **Limitation:** Unused during one session does not mean safe to delete.
- **Link:** https://developer.chrome.com/docs/devtools/coverage/

## Sitebulb
- **Best for:** Compare response vs rendered content across a crawl
- **How to use it:** Enable JS rendering where required, compare content, links and canonical signals.
- **Limitation:** Availability of reports can depend on software version/license.
- **Link:** https://sitebulb.com/

## Screaming Frog SEO Spider
- **Best for:** Crawl pages with JS rendering and compare signals
- **How to use it:** Run HTML-only and JavaScript-rendered crawls with consistent scope.
- **Limitation:** JS rendering settings and crawling limits matter.
- **Link:** https://www.screamingfrog.co.uk/seo-spider/

## Wappalyzer
- **Best for:** Initial clue about the technology stack
- **How to use it:** Check a public URL and note detected frameworks and libraries.
- **Limitation:** Detection is a clue, not proof of rendering architecture.
- **Link:** https://www.wappalyzer.com/

## BuiltWith
- **Best for:** Background information on site technologies
- **How to use it:** Look up the domain and confirm important tech with development team.
- **Limitation:** Analytics tags or jQuery alone do not imply a client-rendered website.
- **Link:** https://builtwith.com/

## PageSpeed Insights
- **Best for:** Measure lab and available field performance
- **How to use it:** Run representative pages. check LCP, INP, CLS and opportunities.
- **Limitation:** Lab and field numbers differ. Performance is not solely JS.
- **Link:** https://pagespeed.web.dev/

## View Rendered Source
- **Best for:** Convenient comparison of page response and rendered page
- **How to use it:** Use browser tool/extension to compare source and DOM.
- **Limitation:** Use Google tools too when Google-specific rendering matters.
- **Link:** https://chromewebstore.google.com/detail/view-rendered-source/ejgngohbdedoabanmclafpkoogegdpob

## NoJS Side-by-Side
- **Best for:** Visual clue about dependence on JavaScript
- **How to use it:** Open the tool's website and add the bookmarklet to your bookmarks bar. Visit the page you want to test and click the bookmarklet. Compare how the page appears with and without JavaScript.
- **Limitation:** Some websites block the tool from displaying their pages. Differences between the two views do not automatically mean Google cannot index the content.
- **Link:** https://workeffortwaste.github.io/nojs-side-by-side/

## Google JS SEO training
- **Best for:** Understanding how Google crawls, renders and indexes JavaScript websites.
- **How to use it:** Read Google's guide to understand how JavaScript affects content, links and indexing before starting the audit.
- **Limitation:** Main source for Google-specific claims.
- **Link:** https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics

## Google: Fix Search-Related JavaScript Problems
- **Best for:** Understanding why Google may not see important content on JavaScript websites.
- **How to use it:** Use this guide when Google cannot render important content or when you find JavaScript errors. Follow the relevant troubleshooting steps.
- **Limitation:** Explains possible causes and solutions. You still need to test the affected URLs.
- **Link:** https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript

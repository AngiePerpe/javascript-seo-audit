# Tools & resources

Use the exact names here in audit notes.


## Google Search Console

Best for: Google-specific live tests, index evidence and site reports

How to use: Open URL Inspection and enter a URL. Check the indexed version, then click Test Live URL to see how Google currently renders the page. Compare the HTML and screenshot.

Limit: Requires verified access. The live test does not guarantee that Google has indexed the same content.

Link: https://search.google.com/search-console/about


## Google Rich Results Test

Best for: Checking supported structured data and potential rich result eligibility

How to use: Enter a public URL. Inspect Google's tested HTML and any recognized structured data.

Limit: It is not a full indexability audit and does not prove indexing.

Link: https://search.google.com/test/rich-results


## Chrome DevTools

Best for: Compare browser DOM, inspect links, network and errors

How to use: View source for initial HTML. Use Elements for DOM, Network for responses, Console for errors.

Limit: Browser rendering is not Google's exact result.

Link: https://developer.chrome.com/docs/devtools/


## Chrome DevTools: Network Panel

Best for: Finding failed JavaScript files, API requests and other resources that may affect SEO.

How to use: Open the page in Chrome and press F12. Click Network and reload the page. Check the Status column for errors such as 404, 500 or (failed). Click a failed request to see its details. Check whether important content or links are missing because of the error.

Limit: Not every failed request is an SEO issue. Check whether it affects content, links or other elements Google needs to access.

Link: https://developer.chrome.com/docs/devtools/network/


## Chrome DevTools: Coverage

Best for: Spot potential unused CSS or JavaScript

How to use: Open Chrome DevTools → More tools → Coverage. Reload the page and look for code that was not used during the test.

Limit: Unused during one session does not mean safe to delete.

Link: https://developer.chrome.com/docs/devtools/coverage/


## Sitebulb

Best for: Compare response vs rendered content across a crawl

How to use: Enable JS rendering where required, compare content, links and canonical signals.

Limit: Availability of reports can depend on software version/license.

Link: https://sitebulb.com/


## Screaming Frog SEO Spider

Best for: Crawl pages with JS rendering and compare signals

How to use: Run HTML-only and JavaScript-rendered crawls with consistent scope.

Limit: JS rendering settings and crawling limits matter.

Link: https://www.screamingfrog.co.uk/seo-spider/


## Wappalyzer

Best for: Initial clue about the technology stack

How to use: Check a public URL and note detected frameworks and libraries.

Limit: Detection is a clue, not proof of rendering architecture.

Link: https://www.wappalyzer.com/


## BuiltWith

Best for: Background information on site technologies

How to use: Look up the domain and confirm important tech with development team.

Limit: Analytics tags or jQuery alone do not imply a client-rendered website.

Link: https://builtwith.com/


## PageSpeed Insights

Best for: Measure lab and available field performance

How to use: Run representative pages. check LCP, INP, CLS and opportunities.

Limit: Lab and field numbers differ. Performance is not solely JS.

Link: https://pagespeed.web.dev/


## View Rendered Source

Best for: Convenient comparison of page response and rendered page

How to use: Use browser tool/extension to compare source and DOM.

Limit: Use Google tools too when Google-specific rendering matters.

Link: https://chromewebstore.google.com/detail/view-rendered-source/ejgngohbdedoabanmclafpkoogegdpob


## NoJS Side-by-Side

Best for: Visual clue about dependence on JavaScript

How to use: Open the tool's website and add the bookmarklet to your bookmarks bar. Visit the page you want to test and click the bookmarklet. Compare how the page appears with and without JavaScript.

Limit: Some websites block the tool from displaying their pages. Differences between the two views do not automatically mean Google cannot index the content.

Link: https://workeffortwaste.github.io/nojs-side-by-side/


## Google JavaScript SEO Basics

Best for: Understanding how Google crawls, renders and indexes JavaScript websites.

How to use: Read Google's guide to understand how JavaScript affects content, links and indexing before starting the audit.

Limit: Main source for Google-specific claims.

Link: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics


## Google Fix JavaScript Search Issues

Best for: Understanding why Google may not see important content on JavaScript websites.

How to use: Use Google's troubleshooting guide when content, links or metadata are missing from Google's rendered page. Work through the causes that match what you found.

Limit: Explains possible causes and solutions. You still need to test the affected URLs.

Link: https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript


## Sitebulb JavaScript SEO Training

Best for: Original free course in the uploaded workbook

How to use: Use as a deeper training reference.

Limit: Training resource, not an audit tool.

Link: https://sitebulb.com/javascript-seo-training/

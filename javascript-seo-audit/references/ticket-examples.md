# Developer ticket examples

Two teaching examples from the JavaScript SEO Audit Manual. They are fictional, not findings from a real website. Use them as models for tone, level of detail and structure. When you write a real ticket for the user, replace the placeholders with their real URLs, evidence and screenshots (or a description of the screenshot they should attach).

Which type to use:

- **Defect:** you have confirmed a problem with evidence and know what correct looks like.
- **Investigation:** something looks different between raw and rendered HTML, but you do not yet know whether Google is affected. The ticket asks for testing and a decision, not a fix.

## Example 1: Confirmed defect

**Title:** SEO Developer Ticket: JavaScript Changes the Canonical URL

**Type and priority**

Type: Defect
Priority: High if it affects important, indexable pages at scale. Confirm actual impact before assigning priority.

**Affected URLs**

- Example: https://example.com/shoes/running-shoe
- Affected area: Product pages

**Issue description**

JavaScript changes the product page's canonical URL to the main shoes category. In this fictional example, the product page has unique content and is intended to be indexed as its own page.

**Actual behavior**

Initial HTML:

```html
<link rel="canonical" href="https://example.com/shoes/running-shoe">
```

Rendered HTML:

```html
<link rel="canonical" href="https://example.com/shoes">
```

**Expected behavior**

The initial and rendered HTML contain the intended product page canonical:

```html
<link rel="canonical" href="https://example.com/shoes/running-shoe">
```

**Potential SEO impact**

Google may interpret the category page as the preferred URL rather than the product page. Canonical tags are signals, not guarantees, so confirm the impact with the available evidence.

**Steps to reproduce**

1. Open the product URL in Chrome.
2. Press Ctrl + U and search for rel="canonical".
3. Open Chrome DevTools, Elements, and search for the same tag.
4. Compare the initial and rendered canonical URLs.
5. Use Google Search Console, URL Inspection, to review the user-declared and Google-selected canonicals where data is available.

**Evidence**

[Insert an original screenshot showing initial HTML and rendered HTML side by side. Include URL, date and the tool used.]

**Acceptance criteria**

- The intended canonical URL is present for the affected product page.
- JavaScript does not replace it with an incorrect URL.
- Representative affected product pages pass the same checks after deployment.

**References**

- Google Search Central: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics

## Example 2: Investigation

**Title:** SEO Developer Ticket: Main Navigation Links Depend on JavaScript

**Type and priority**

Type: Investigation
Priority: Needs review. Set priority after assessing the pages and crawlability.

**Affected URLs**

- Example: https://example.com/
- Affected area: Main navigation

**Issue description**

Important navigation links are missing from the initial HTML and appear only after JavaScript runs. Confirm whether Google can discover and follow the rendered links. JavaScript-dependent links are not automatically an SEO defect.

**Actual behavior**

In this fictional scenario, a response-versus-render comparison shows that JavaScript adds navigation links that are absent from the initial HTML.

**Expected behavior**

Important links use crawlable HTML anchor elements with valid href destinations. Where feasible, the site avoids unnecessary dependence on JavaScript for critical navigation.

**Potential SEO impact**

Some crawlers may not discover links that depend on JavaScript. Google can process links in rendered HTML, so further testing is needed before calling this a confirmed indexing issue.

**Steps to reproduce**

1. Run a Sitebulb crawl with appropriate JavaScript rendering settings.
2. Compare internal links in initial and rendered HTML.
3. List important links added only after rendering.
4. Check that each rendered link uses an `<a>` element with an href to a real URL.
5. Use Google Search Console live rendering tools to inspect important pages where access is available.

**Evidence**

[Insert a Sitebulb Response vs Render screenshot, or another screenshot the user has permission to share.]

**Acceptance criteria**

- Document which navigation links depend on JavaScript.
- Confirm whether the links are crawlable in Google's rendered HTML.
- Agree whether implementation changes are required.
- Create a separate defect ticket if testing identifies a confirmed problem.

**References**

- Google Search Central: https://developers.google.com/search/docs/crawling-indexing/links-crawlable

## What these examples teach

- State the type and priority up front, and let an investigation say "Needs review" instead of guessing a priority.
- Show initial HTML and rendered HTML side by side when JavaScript changes something.
- Say "signal, not guarantee" where Google may choose differently, so the ticket does not overpromise.
- Make acceptance criteria checkable. An investigation's criteria can be about decisions (document, confirm, agree, create a follow-up ticket) rather than code.
- Name the Google documentation that backs the claim.

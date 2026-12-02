#!/usr/bin/env python3
"""Quick first-pass check of the INITIAL HTML of a URL (what the server sends before any JavaScript runs).

Usage:
    python3 quick_check.py https://example.com/page [more URLs...]
    python3 quick_check.py --json https://example.com/page

What it covers (maps to the audit checklist IDs):
    A07  noindex in meta robots or X-Robots-Tag header
    A08  canonical in initial HTML
    A09  HTTP status code
    A10  redirect chain
    A11  robots.txt rules that block the page or likely JS/CSS paths
    A13  internal links: <a href> count vs. anchors without a usable href, onclick-only elements
    A14  fragment (#/route) style links
    A16  title and meta description
    A17  H1 and amount of visible text (empty app shell signal)
    A20  images with missing src or alt
    A22  JSON-LD blocks present in initial HTML
    A23  hreflang tags in initial HTML

What it can NOT do: it does not run JavaScript. Anything that only appears after JS runs is
invisible here. A difference between this output and the browser DOM is a clue to investigate
with the rendered views (Chrome DevTools, View Rendered Source, Search Console Test Live URL),
not a finding by itself. Standard library only, no installs needed.
"""
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; JSSEOAuditQuickCheck/1.0)"
GOOGLEBOT = "Googlebot"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url, follow=True, max_hops=8):
    """Return (final_url, status, headers, body_bytes, chain)."""
    chain = []
    opener = urllib.request.build_opener(NoRedirect)
    current = url
    for _ in range(max_hops):
        req = urllib.request.Request(current, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
        try:
            resp = opener.open(req, timeout=20)
            body = resp.read(3_000_000)
            return current, resp.status, dict(resp.headers), body, chain
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308) and follow:
                loc = e.headers.get("Location")
                chain.append((e.code, current, loc))
                if not loc:
                    return current, e.code, dict(e.headers), b"", chain
                current = urllib.parse.urljoin(current, loc)
                continue
            body = b""
            try:
                body = e.read(1_000_000)
            except Exception:
                pass
            return current, e.code, dict(e.headers), body, chain
    return current, None, {}, b"", chain


class Page(HTMLParser):
    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base = base
        self.title = ""
        self._in_title = False
        self._in = []  # tag stack for text collection
        self.meta = {}
        self.canonicals = []
        self.hreflang = []
        self.h1 = []
        self._h1_open = False
        self.links_ok = []
        self.links_no_href = 0
        self.links_js_href = 0
        self.links_fragment = []
        self.onclick_non_anchor = 0
        self.imgs = 0
        self.imgs_no_src = 0
        self.imgs_no_alt = 0
        self.jsonld = 0
        self.scripts = 0
        self.script_srcs = []
        self.css_hrefs = []
        self.text_chars = 0
        self.root_ids = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self._in.append(tag)
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            name = (a.get("name") or a.get("property") or "").lower()
            if name:
                value = a.get("content", "")
                self.meta[name] = ", ".join(filter(None, (self.meta.get(name, ""), value)))
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if "canonical" in rel.split():
                self.canonicals.append(a.get("href", ""))
            if "alternate" in rel.split() and a.get("hreflang"):
                self.hreflang.append((a.get("hreflang"), a.get("href", "")))
            if "stylesheet" in rel.split() and a.get("href"):
                self.css_hrefs.append(urllib.parse.urljoin(self.base, a["href"]))
        elif tag == "h1":
            self._h1_open = True
            self.h1.append("")
        elif tag == "a":
            href = a.get("href")
            if href is None or href.strip() == "":
                self.links_no_href += 1
            elif href.strip().lower().startswith("javascript:"):
                self.links_js_href += 1
            elif href.strip().startswith("#/") or href.strip().startswith("#!"):
                self.links_fragment.append(href.strip())
            elif href.strip().startswith("#"):
                pass  # in-page anchor, ignore
            elif href.strip().lower().startswith(("mailto:", "tel:")):
                pass
            else:
                self.links_ok.append(urllib.parse.urljoin(self.base, href.strip()))
        elif tag == "img":
            self.imgs += 1
            src = a.get("src", "").strip()
            srcset = a.get("srcset", "").strip()
            if not (src and not src.lower().startswith("data:")) and not srcset:
                self.imgs_no_src += 1
            if "alt" not in a:
                self.imgs_no_alt += 1
        elif tag == "script":
            self.scripts += 1
            if a.get("type", "").lower() == "application/ld+json":
                self.jsonld += 1
            if a.get("src"):
                self.script_srcs.append(urllib.parse.urljoin(self.base, a["src"]))
        if tag not in ("a", "button", "script", "style") and "onclick" in a:
            self.onclick_non_anchor += 1
        if tag == "div" and a.get("id", "").lower() in ("root", "app", "__next", "__nuxt", "___gatsby"):
            self.root_ids.append(a.get("id"))

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "h1":
            self._h1_open = False
        if self._in and self._in[-1] == tag:
            self._in.pop()
        elif tag in self._in:
            while self._in and self._in.pop() != tag:
                pass

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._h1_open and self.h1:
            self.h1[-1] += data
        if "script" in self._in or "style" in self._in or "noscript" in self._in or "title" in self._in:
            return
        self.text_chars += len(data.strip())


def robots_info(url):
    p = urllib.parse.urlparse(url)
    robots_url = f"{p.scheme}://{p.netloc}/robots.txt"
    out = {"robots_url": robots_url}
    try:
        final, status, headers, body, _ = fetch(robots_url)
    except (urllib.error.URLError, OSError, ValueError) as exc:
        out["status"] = None
        out["note"] = f"robots.txt unavailable; crawl permission unknown: {type(exc).__name__}"
        return out, None
    out["status"] = status
    if status != 200:
        out["note"] = "robots.txt did not return 200; no rules parsed, verify crawl permission separately"
        return out, None
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(body.decode("utf-8", "replace").splitlines())
    out["page_allowed_for_googlebot"] = rp.can_fetch(GOOGLEBOT, url)
    return out, rp


def check(url):
    r = {"url": url}
    final, status, headers, body, chain = fetch(url)
    r["final_url"] = final
    r["status"] = status
    r["redirect_chain"] = [{"code": c, "from": f, "to": t} for c, f, t in chain]
    headers = {key.lower(): value for key, value in headers.items()}
    xrobots = headers.get("x-robots-tag")
    r["x_robots_tag"] = xrobots
    r["content_type"] = headers.get("Content-Type") or headers.get("content-type")
    html = body.decode("utf-8", "replace")
    r["html_bytes"] = len(body)
    pg = Page(final)
    try:
        pg.feed(html)
    except Exception as e:  # malformed HTML should not stop the audit
        r["parse_warning"] = str(e)
    robots_meta = pg.meta.get("robots", "")
    googlebot_meta = pg.meta.get("googlebot", "")
    r["meta_robots"] = robots_meta or None
    r["meta_googlebot"] = googlebot_meta or None
    r["noindex_in_initial_html_or_headers"] = any(
        re.search(r"\b(noindex|none)\b", (v or "").lower()) is not None
        for v in (robots_meta, googlebot_meta, xrobots)
    )
    r["title"] = pg.title.strip() or None
    r["meta_description"] = pg.meta.get("description") or None
    r["canonicals"] = pg.canonicals
    r["h1"] = [h.strip() for h in pg.h1]
    r["visible_text_chars_in_initial_html"] = pg.text_chars
    r["app_root_containers"] = pg.root_ids
    r["links"] = {
        "crawlable_a_href": len(pg.links_ok),
        "a_without_href": pg.links_no_href,
        "a_with_javascript_href": pg.links_js_href,
        "fragment_route_links": pg.links_fragment[:10],
        "non_anchor_elements_with_onclick": pg.onclick_non_anchor,
    }
    r["images"] = {"total": pg.imgs, "missing_real_src": pg.imgs_no_src, "missing_alt_attribute": pg.imgs_no_alt}
    r["json_ld_blocks"] = pg.jsonld
    r["hreflang"] = pg.hreflang[:30]
    r["script_tags"] = pg.scripts

    robots, rp = robots_info(final)
    if rp is not None:
        resources = pg.script_srcs + pg.css_hrefs
        origin = urllib.parse.urlsplit(final)
        same_origin = lambda s: urllib.parse.urlsplit(s)[:2] == origin[:2]
        blocked = [s for s in resources if same_origin(s) and not rp.can_fetch(GOOGLEBOT, s)]
        robots["cross_origin_resources_not_checked"] = [s for s in resources if not same_origin(s)][:20]
        robots["blocked_scripts_or_styles_for_googlebot"] = blocked[:20]
    r["robots_txt"] = robots

    flags = []
    if status and status >= 400:
        flags.append(f"A09: URL returns HTTP {status}.")
    if len(chain) > 1:
        flags.append(f"A10: redirect chain with {len(chain)} hops.")
    if r["noindex_in_initial_html_or_headers"]:
        flags.append("A07: noindex found in initial HTML or headers. Removing it with JavaScript is not a reliable fix.")
    if not pg.canonicals:
        flags.append("A08: no canonical in initial HTML (check whether JavaScript adds one, and what Google selects).")
    elif len(pg.canonicals) > 1:
        flags.append("A08: more than one canonical tag in initial HTML.")
    if robots.get("page_allowed_for_googlebot") is False:
        flags.append("A11: robots.txt blocks this URL for Googlebot.")
    if robots.get("blocked_scripts_or_styles_for_googlebot"):
        flags.append("A11: robots.txt blocks JS or CSS files the page loads.")
    if pg.links_no_href or pg.links_js_href or pg.onclick_non_anchor:
        flags.append("A13: some links or click targets are not real <a href> links. Verify they lead to important URLs.")
    if pg.links_fragment:
        flags.append("A14: #/fragment style routes found. Distinct indexable pages need real URLs.")
    if not pg.title:
        flags.append("A16: no <title> in initial HTML (check the rendered DOM).")
    if not pg.meta.get("description"):
        flags.append("A16: no meta description in initial HTML (optional, check the rendered DOM).")
    if not pg.h1:
        flags.append("A17: no H1 in initial HTML (check the rendered DOM).")
    if pg.text_chars < 300 and (pg.root_ids or pg.scripts > 3):
        flags.append("A17: very little visible text in initial HTML and an app-style root container. Likely client-side rendered: compare with the rendered DOM.")
    if pg.imgs_no_src:
        flags.append("A20: some images have no real src in initial HTML (lazy loading or placeholder).")
    r["flags_to_verify"] = flags
    r["note"] = ("These are signals from the initial HTML only. Each flag is something to verify against the "
                 "rendered view, not a confirmed SEO issue.")
    return r


def main(argv):
    as_json = "--json" in argv
    urls = [a for a in argv if not a.startswith("--")]
    if not urls:
        print(__doc__)
        return 1
    results = []
    for u in urls:
        if "://" in u and not u.startswith(("http://", "https://")):
            results.append({"url": u, "error": "Only HTTP and HTTPS URLs are supported."})
            continue
        candidates = [u] if u.startswith(("http://", "https://")) else ["https://" + u]
        last_err = None
        for cand in candidates:
            try:
                results.append(check(cand))
                last_err = None
                break
            except Exception as e:  # report the error without retrying over plain HTTP
                last_err = {"url": cand, "error": f"{type(e).__name__}: {e}"}
        if last_err:
            results.append(last_err)
    if as_json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            print("=" * 78)
            print(r["url"])
            if "error" in r:
                print("  ERROR:", r["error"])
                continue
            print(f"  Status: {r['status']}  Final URL: {r['final_url']}")
            for hop in r["redirect_chain"]:
                print(f"    redirect {hop['code']}: {hop['from']} -> {hop['to']}")
            print(f"  Title: {r['title']}")
            print(f"  Meta description: {r['meta_description']}")
            print(f"  Canonical(s): {r['canonicals'] or 'none'}")
            print(f"  Meta robots: {r['meta_robots']}  X-Robots-Tag: {r['x_robots_tag']}")
            print(f"  H1: {r['h1'] or 'none'}")
            print(f"  Visible text chars (initial HTML): {r['visible_text_chars_in_initial_html']}")
            print(f"  Links: {r['links']}")
            print(f"  Images: {r['images']}")
            print(f"  JSON-LD blocks: {r['json_ld_blocks']}  hreflang tags: {len(r['hreflang'])}")
            print(f"  robots.txt: {r['robots_txt']}")
            print("  Flags to verify:")
            for f in r["flags_to_verify"] or ["none"]:
                print("   -", f)
            print("  ", r["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

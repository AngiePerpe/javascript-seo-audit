#!/usr/bin/env python3
"""Read only initial HTML for supplied public URLs. No JS execution and no Google tests.
Usage: python3 scripts/quick_check.py https://example.com/ https://example.com/products --json
"""
import argparse, html.parser, http.client, json, sys, urllib.request, urllib.error

LIMITS='Initial HTML only. No JS execution. No Google rendering or indexing verification.'

class Parser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title=False; self.svg_depth=0; self.titles=[]; self.links=[]
        self.canonicals=[]; self.robots=[]; self.googlebot=[]; self.scripts=0; self.noscript=0
    def handle_starttag(self,tag,attrs):
        # Attributes without a value arrive as None, for example <link rel>
        a={k:v or '' for k,v in attrs}
        if tag=='svg': self.svg_depth+=1
        # SVG icons have their own <title>, which is not the page title
        elif tag=='title' and not self.svg_depth: self.in_title=True; self.titles.append('')
        elif tag=='a': self.links.append(a.get('href'))
        elif tag=='script': self.scripts+=1
        elif tag=='noscript': self.noscript+=1
        elif tag=='link' and 'canonical' in a.get('rel','').lower().split(): self.canonicals.append(a.get('href'))
        elif tag=='meta':
            name=a.get('name','').strip().lower()
            if name=='robots': self.robots.append(a.get('content'))
            elif name.startswith('googlebot'): self.googlebot.append(f"{name}: {a.get('content','')}")
    def handle_endtag(self,tag):
        if tag=='title': self.in_title=False
        elif tag=='svg': self.svg_depth=max(0,self.svg_depth-1)
    def handle_data(self,data):
        if self.in_title: self.titles[-1]+=data

def read_response(url,res):
    status=res.status
    result=dict(url=url,final_url=res.url,status=status,x_robots_tag=res.headers.get_all('X-Robots-Tag') or [])
    warning=LIMITS
    if status>=400:
        warning=f'The server returned HTTP {status}. This can be the real page status or a block on automated requests, so confirm it in a browser. '+LIMITS
    if 'html' not in res.headers.get('Content-Type','').lower():
        return dict(result,error='Not an HTML response',warning=warning)
    p=Parser(); p.feed(res.read(2500000).decode('utf-8','replace'))
    return dict(result,title=p.titles[0].strip() if p.titles else '',title_count=len(p.titles),canonical=p.canonicals,
        meta_robots=p.robots,meta_googlebot=p.googlebot,link_count=len(p.links),links_without_href=sum(not v for v in p.links),
        script_elements=p.scripts,noscript_elements=p.noscript,warning=warning)

def check(url):
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'JavaScriptSEOLearningAudit/2.0'})
        try: res=urllib.request.urlopen(req,timeout=12)
        except urllib.error.HTTPError as e: res=e  # 4xx and 5xx pages are still valid responses to report
        with res: return read_response(url,res)
    except (OSError,ValueError,http.client.HTTPException) as e:
        return dict(url=url,error=str(e) or type(e).__name__,warning='Access unavailable. No test completed.')

def main():
    # Windows consoles may not support every character found in page titles
    if hasattr(sys.stdout,'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    ap=argparse.ArgumentParser(); ap.add_argument('urls',nargs='+'); ap.add_argument('--json',action='store_true'); args=ap.parse_args()
    results=[check(u) for u in args.urls]
    print(json.dumps(results,indent=2,ensure_ascii=False) if args.json else '\n'.join(str(r) for r in results))
if __name__=='__main__': main()

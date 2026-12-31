#!/usr/bin/env python3
"""Generate Excel, HTML and copy-ready developer tickets from a verified audit JSON.
No external Python packages. Does not crawl or infer audit findings.
Usage: python3 scripts/generate_reports.py audit.json --out output-folder
"""
import argparse, base64, collections, datetime, html, json, pathlib, re, zipfile
from xml.sax.saxutils import escape as xe

STATUSES = ('Pending','Pass','Issue','Needs review','N/A')
CHECK_IDS = [f'A{i:02d}' for i in range(1,31)]
CHECKLIST = pathlib.Path(__file__).resolve().parent.parent/'references'/'checklist.md'

def load_checklist():
    """Return {check ID: (name, pass criteria, tools, stage)} from the bundled checklist, or {} if it is missing."""
    if not CHECKLIST.is_file(): return {}
    info={}
    for part in re.split(r'^## ',CHECKLIST.read_text(encoding='utf-8'),flags=re.M)[1:]:
        head=re.match(r'(A\d{2}) · (.+)',part)
        crit=re.search(r'^Pass criteria: (.+)$',part,re.M)
        tools=re.search(r'^Tools: (.+)$',part,re.M)
        stage=re.search(r'^Stage: (.+)$',part,re.M)
        if head: info[head[1]]=(head[2].strip(),crit[1].strip() if crit else '',tools[1].strip() if tools else '',stage[1].strip() if stage else '')
    return info

# Cell styles: 0 = body text (wrapped, top aligned), 1 = header row, 2 = sheet title, 3 = bold label
DXF_COLORS=(('Pass','FFD9EFDD','FF1E6B34'),('Issue','FFF9D9D6','FF9C2219'),('Needs review','FFFFEBC2','FF8A5200'),('Pending','FFE7E5E0','FF555555'),('N/A','FFE7E5E0','FF555555'),('High','FFF9D9D6','FF9C2219'),('Medium','FFFFEBC2','FF8A5200'),('Low','FFE7E5E0','FF555555'))
def _xf(font,fill,vertical): return f'<xf numFmtId="0" fontId="{font}" fillId="{fill}" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="{vertical}" wrapText="1"/></xf>'
_side=lambda n: f'<{n} style="thin"><color rgb="FFDEDBD4"/></{n}>'
STYLES='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="4"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font><font><b/><sz val="16"/><color rgb="FFFFBD59"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF353333"/><bgColor indexed="64"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFF6F5F2"/><bgColor indexed="64"/></patternFill></fill></fills><borders count="2"><border><left/><right/><top/><bottom/><diagonal/></border><border>'+''.join(map(_side,('left','right','top','bottom')))+'<diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="4">'+_xf(0,0,'top')+_xf(1,2,'center')+_xf(2,2,'center')+_xf(3,3,'top')+'</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles><dxfs count="'+str(len(DXF_COLORS))+'">'+''.join(f'<dxf><font><b/><color rgb="{fg}"/></font><fill><patternFill patternType="solid"><fgColor rgb="{bg}"/><bgColor rgb="{bg}"/></patternFill></fill></dxf>' for _,bg,fg in DXF_COLORS)+'</dxfs></styleSheet>'
def col_letter(col):
    n=col+1; letters=''
    while n: n,rem=divmod(n-1,26); letters=chr(65+rem)+letters
    return letters

def xlsx_cell(value, row, col, style):
    ref=f'{col_letter(col)}{row}'
    if isinstance(value,(int,float)) and not isinstance(value,bool):
        return f'<c r="{ref}" s="{style}"><v>{value}</v></c>'
    return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{xe(str(value if value is not None else ""))}</t></is></c>'

def sheet_xml(rows,widths,first=False):
    """Two-column sheets are label and value lists. Wider sheets are tables with filters, status colors and dropdowns."""
    listing=len(widths)==2
    body=[]
    for i,rec in enumerate(rows,1):
        style=lambda j: (2 if listing else 1) if i==1 else 3 if listing and j==0 else 0
        height=' ht="30" customHeight="1"' if i==1 else ''
        body.append(f'<row r="{i}"{height}>'+''.join(xlsx_cell(v,i,j,style(j)) for j,v in enumerate(rec))+'</row>')
    cols='<cols>'+''.join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i,w in enumerate(widths,1))+'</cols>'
    extras=''
    if not listing and len(rows)>1:
        extras=f'<autoFilter ref="A1:{col_letter(len(widths)-1)}{len(rows)}"/>'
        priority=0; validations=[]
        for name,values in (('Status',STATUSES),('Priority',('High','Medium','Low'))):
            if name not in rows[0]: continue
            c=col_letter(rows[0].index(name)); ref=f'{c}2:{c}{len(rows)}'; rules=''
            for k,(label,_,_) in enumerate(DXF_COLORS):
                if label in values:
                    priority+=1; rules+=f'<cfRule type="cellIs" dxfId="{k}" priority="{priority}" operator="equal"><formula>"{label}"</formula></cfRule>'
            extras+=f'<conditionalFormatting sqref="{ref}">{rules}</conditionalFormatting>'
            validations.append(f'<dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="{ref}"><formula1>"{",".join(values)}"</formula1></dataValidation>')
        if validations: extras+=f'<dataValidations count="{len(validations)}">{"".join(validations)}</dataValidations>'
    # Tables keep the header row, check ID and check name in view while scrolling
    pane='<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>' if listing else '<pane xSplit="2" ySplit="1" topLeftCell="C2" activePane="bottomRight" state="frozen"/>'
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr><sheetViews><sheetView showGridLines="0"{" tabSelected=" + chr(34) + "1" + chr(34) if first else ""} workbookViewId="0">{pane}</sheetView></sheetViews>{cols}<sheetData>{"".join(body)}</sheetData>{extras}<pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>'

def export_xlsx(dest,sheets):
    """sheets: {tab name: (rows, column widths)}"""
    book='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'+''.join(f'<sheet name="{xe(n)}" sheetId="{i}" r:id="rId{i}"/>' for i,n in enumerate(sheets,1))+'</sheets></workbook>'
    rel='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'+''.join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1,len(sheets)+1))+f'<Relationship Id="rId{len(sheets)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>'
    ct='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'+''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1,len(sheets)+1))+'</Types>'
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml',ct)
        z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        z.writestr('xl/workbook.xml',book)
        z.writestr('xl/styles.xml',STYLES)
        z.writestr('xl/_rels/workbook.xml.rels',rel)
        for i,(rows,widths) in enumerate(sheets.values(),1):z.writestr(f'xl/worksheets/sheet{i}.xml',sheet_xml(rows,widths,first=i==1))

def ticket_fields(x,default_criteria):
    """Return (title, [(label, value)]) for one confirmed issue. Used by the Markdown file and the HTML report."""
    return f'DEFECT - SEO - {x["id"]}: {x["name"] or "Confirmed JavaScript SEO issue"}',[
        ('Priority',x['priority'] or 'Confirm with the team'),
        ('Affected URL',x['url'] or '[Add URL]'),
        ('Problem',x['issue'] or '[Describe confirmed behavior]'),
        ('Evidence',x['evidence']),
        ('How to reproduce',x['test_method'] or '[Add exact steps]'),
        ('Expected result',x['recommendation'] or '[Add expected result]'),
        ('Acceptance criteria',x['acceptance_criteria'] or default_criteria.get(x['id']) or '[Specify how to verify the fix and which pages to retest]')]

# Copies formatted text for email and Jira, with plain text as a second format. Works when the report is opened as a local file.
COPY_JS='''
function plain(el){return [...el.querySelectorAll('.ticket-body')].map(t=>[...t.children].map(c=>c.textContent.trim()).join('\\n')).join('\\n\\n---\\n\\n')}
function rich(el){return [...el.querySelectorAll('.ticket-body')].map(t=>t.innerHTML).join('<hr>')}
function fallback(html,text){const h=e=>{e.preventDefault();e.clipboardData.setData('text/html',html);e.clipboardData.setData('text/plain',text)};document.addEventListener('copy',h);let ok=false;try{ok=document.execCommand('copy')}finally{document.removeEventListener('copy',h)}return ok}
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{const el=document.getElementById(b.dataset.copy),html=rich(el),text=plain(el),label=b.dataset.label||(b.dataset.label=b.textContent);let ok=false;try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([html],{type:'text/html'}),'text/plain':new Blob([text],{type:'text/plain'})})]);ok=true}catch(e){ok=fallback(html,text)}b.textContent=ok?'Copied':'Copy failed. Select the text instead.';setTimeout(()=>{b.textContent=label},2000)}));
'''

def esc(s): return html.escape(str(s or ''),quote=True)

def build(d,out):
    out.mkdir(parents=True,exist_ok=True)
    site=d.get('site','Unspecified site')
    raw={x.get('id'):x for x in d.get('checks',[]) if isinstance(x,dict) and x.get('id') in CHECK_IDS}
    info=load_checklist()
    checks=[]
    for cid in CHECK_IDS:
        x=raw.get(cid,{})
        std_name,_,std_tools,stage=info.get(cid,('','','',''))
        status=x.get('status','Pending')
        if status not in STATUSES: status='Needs review'
        evidence=x.get('evidence','')
        if status in ('Pass','Issue') and not str(evidence).strip():status='Needs review'
        if not x: status='Pending'
        checks.append(dict(id=cid,stage=stage,name=x.get('name') or std_name,status=status,url=x.get('url',''),test_method=x.get('test_method',''),evidence=evidence,issue=x.get('issue',''),recommendation=x.get('recommendation',''),acceptance_criteria=x.get('acceptance_criteria',''),notes=x.get('notes',''),priority=x.get('priority',''),verified_by=x.get('verified_by',''),blocked_reason=x.get('blocked_reason',''),tools_needed=x.get('tools_needed') or std_tools,coverage_limits=x.get('coverage_limits','')))
    counts=collections.Counter(x['status'] for x in checks)
    default_criteria={cid:f'{c} Retest the affected URL and other pages using the same template.' for cid,(_,c,*_rest) in info.items() if c}
    # Checks without a result, and completed checks that covered only part of the scope
    incomplete=[x for x in checks if x['status'] in ('Needs review','Pending')]
    limited=[x for x in checks if x['status'] in ('Pass','Issue') and x['coverage_limits']]
    done=len(checks)-len(incomplete)
    reason=lambda x: x['blocked_reason'] or x['notes'] or x['evidence'] or 'No reason recorded.'
    next_step=lambda x: x['recommendation'] or 'Follow the steps for this check in the checklist.'
    findings=[x for x in checks if x['status']=='Issue']
    title=f'JavaScript SEO Audit | {site}'
    rows=[['Check ID','Audit check','Status','Affected URL','Test method','Evidence','Finding','Priority','Recommended next step']]
    tickets=[(x['id'],*ticket_fields(x,default_criteria)) for x in findings]
    open_ids=', '.join(x['id'] for x in incomplete)
    summary=[['JavaScript SEO Audit','by Angie Perperidou'],['Website',site],['Audit date',d.get('date',datetime.date.today().isoformat())],['Audit mode',d.get('mode','AI-assisted')],['Checks with a result',f'{done} of {len(checks)}'],['Checks not completed',f'{len(incomplete)} ({open_ids})' if incomplete else 0],*([s,counts[s]] for s in STATUSES),['Scope and limitations','Only evidence-backed checks are marked Pass or Issue. Untested checks do not count as Pass. A live test does not guarantee indexing.'],*([f'{x["id"]} · {x["priority"] or "Priority to confirm"}',x['issue']] for x in findings),['Tabs in this file','AUDIT CHECKLIST: all 30 checks. CONFIRMED FINDINGS: issues only. NOT COMPLETED: open checks and limited coverage. DEVELOPER TICKETS: ready to copy into Jira or an email.']]
    checkrows=[['Check ID','Audit check','Status','Stage','Affected URL','Test method','Evidence','Finding','Priority','Recommended next step','Acceptance criteria','Limited coverage','Why it could not be completed','Tools','Notes','Verified by']]
    checkrows+=[[x['id'],x['name'],x['status'],x['stage'],x['url'],x['test_method'],x['evidence'],x['issue'],x['priority'],x['recommendation'],x['acceptance_criteria'],x['coverage_limits'],reason(x) if x in incomplete else '',x['tools_needed'],x['notes'],x['verified_by']] for x in checks]
    checkwidths=(10,32,14,14,38,30,55,42,11,42,45,34,34,26,36,24)
    findingsrows=[['Check ID','Audit check','Priority','Affected URL','Finding','Evidence','Recommended next step','Acceptance criteria','Notes']]+[[x[k] for k in ('id','name','priority','url','issue','evidence','recommendation','acceptance_criteria','notes')] for x in findings]
    ticketrows=[['Check ID','Ticket title',*(['Priority','Affected URL','Problem','Evidence','How to reproduce','Expected result','Acceptance criteria'])]]+[[cid,title_,*(v for _,v in fields)] for cid,title_,fields in tickets]
    notdone=[['Check ID','Audit check','Status','Why it could not be completed or what was not covered','Tools needed','Next step']]+[[x['id'],x['name'],x['status'],reason(x),x['tools_needed'],next_step(x)] for x in incomplete]+[[x['id'],x['name'],x['status'],f'Limited coverage: {x["coverage_limits"]}',x['tools_needed'],'Extend the test if this area matters.'] for x in limited]
    export_xlsx(out/'JS_SEO_Audit_Results.xlsx',{'SUMMARY':(summary,(26,100)),'AUDIT CHECKLIST':(checkrows,checkwidths),'CONFIRMED FINDINGS':(findingsrows,(10,32,11,38,42,60,45,50,40)),'NOT COMPLETED':(notdone,(10,34,14,60,40,50)),'DEVELOPER TICKETS':(ticketrows,(10,38,11,38,45,60,35,45,50))})
    cards=''.join(f'<div class="card"><strong>{counts[s]}</strong><span>{esc(s)}</span></div>' for s in STATUSES)
    rhtml=''.join('<tr>'+''.join(f'<td>{esc(x.get(k,""))}</td>' for k in ('id','name','status','url','test_method','evidence','issue','priority','recommendation'))+'</tr>' for x in checks)
    issueblocks=''.join(f'<article class="finding"><p class="eyebrow">{esc(x["id"])} · {esc(x["priority"] or "Priority to confirm")}</p><h3>{esc(x["name"] or x["issue"])}</h3><p>{esc(x["issue"])}</p><p><b>URL:</b> {esc(x["url"])}</p><p><b>Evidence:</b> {esc(x["evidence"])}</p><p><b>Next:</b> {esc(x["recommendation"])}</p></article>' for x in findings)
    ticketcards=''.join(f'<article class="ticket" id="ticket-{esc(cid)}"><button type="button" class="btn" data-copy="ticket-{esc(cid)}">Copy ticket</button><div class="ticket-body"><h3>{esc(t)}</h3>'+''.join(f'<p><b>{esc(k)}:</b> {esc(v)}</p>' for k,v in fields)+'</div></article>' for cid,t,fields in tickets)
    ticketsection=f'<section id="developer-tickets"><h2>Developer tickets</h2><p>Copy one ticket or all of them, then paste into Jira or an email. Confirmed issues only.</p><button type="button" class="btn" data-copy="ticket-list">Copy all {len(tickets)} tickets</button><div id="ticket-list">{ticketcards}</div></section>' if tickets else ''
    ticketlink='<a class="btn" href="#developer-tickets">Go to developer tickets</a>' if tickets else ''
    notdonerows=''.join('<tr>'+''.join(f'<td>{esc(v)}</td>' for v in (x['id'],x['name'],x['status'],reason(x),x['tools_needed'],next_step(x)))+'</tr>' for x in incomplete)
    notdonetable='<div class="tablewrap"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in ('Check ID','Audit check','Status','Why it could not be completed','Tools needed','Next step'))+f'</tr></thead><tbody>{notdonerows}</tbody></table></div>' if incomplete else '<p>Every check has a result.</p>'
    limitedlist='<h3>Completed with limited coverage</h3><ul>'+''.join(f'<li><b>{esc(x["id"])} {esc(x["name"])}:</b> {esc(x["coverage_limits"])}</li>' for x in limited)+'</ul>' if limited else ''
    coverage=f'<section id="not-completed"><h2>Checks we could not complete</h2><p>Checks with a result: {done} of {len(checks)}. Checks not completed: {len(incomplete)}.</p>{notdonetable}{limitedlist}</section>'
    # The Excel file is embedded, so the button works even when the HTML report is shared on its own
    xlsx64=base64.b64encode((out/'JS_SEO_Audit_Results.xlsx').read_bytes()).decode('ascii')
    excelbutton=f'<a class="btn" download="JS_SEO_Audit_Results.xlsx" href="data:application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;base64,{xlsx64}">Download Excel checklist</a>'
    stylesheet='''body{margin:0;background:#f6f5f2;color:#272727;font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}.hero{padding:42px max(5%,calc((100vw - 1200px)/2));background:#292929;color:white}.eyebrow{font-size:12px;letter-spacing:.11em;text-transform:uppercase;color:#b76f14;font-weight:700}.hero .eyebrow{color:#ffbd59}h1{font-size:clamp(28px,4vw,47px);line-height:1.13;margin:6px 0 18px}h2{font-size:25px;margin-top:35px}.container{max-width:1180px;margin:auto;padding:20px 5% 80px}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:12px;margin:26px 0}.card{background:white;border:1px solid #e6e2d9;border-radius:12px;padding:18px}.card strong{display:block;font-size:30px}.card span{color:#666}.finding{background:white;padding:22px;border-left:5px solid #ffbd59;margin:12px 0;border-radius:7px}.tablewrap{overflow-x:auto;background:white;border-radius:10px;border:1px solid #dedbd4}table{border-collapse:collapse;min-width:1100px;width:100%;font-size:12px}th{text-align:left;background:#353333;color:white;white-space:nowrap}td,th{padding:12px 10px;border-bottom:1px solid #eee;vertical-align:top}tr:nth-child(even){background:#faf9f7}.warn{border-left:4px solid #c08020;padding:14px 18px;background:#fff3dc;margin:24px 0}.muted{color:#777}.small{font-size:12px}.btn{display:inline-block;font:600 14px system-ui,-apple-system,Segoe UI,sans-serif;background:#ffbd59;color:#272727;border:0;border-radius:7px;padding:10px 16px;cursor:pointer;text-decoration:none}.actions{display:flex;flex-wrap:wrap;gap:12px}.btn:hover{background:#f0a93c}.btn:focus-visible{outline:3px solid #b76f14;outline-offset:2px}.ticket{background:white;border:1px solid #e6e2d9;border-radius:10px;padding:20px 22px;margin:14px 0;overflow-wrap:anywhere}.ticket .btn{float:right;margin:0 0 10px 16px}.ticket h3{margin:4px 0 12px}.ticket p{margin:8px 0}@media print{.btn{display:none}.hero{background:#292929!important;-webkit-print-color-adjust:exact}body{background:white}.tablewrap{overflow:visible}table{min-width:0;font-size:9px}}'''
    htmlpage=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><style>{stylesheet}</style></head><body><header class="hero"><div class="eyebrow">Angie Perperidou · JavaScript SEO Audit</div><h1>{esc(site)}</h1><p>Audit date: {esc(d.get('date',datetime.date.today().isoformat()))} · Mode: {esc(d.get('mode','AI-assisted'))}</p><div class="actions">{excelbutton}{ticketlink}</div></header><main class="container"><h2>Audit coverage</h2><div class="cards">{cards}</div><div class="warn"><b>Scope and limitations.</b> Only evidence-backed checks are marked Pass or Issue. Checks requiring browser interaction or Search Console data stay Needs review when that evidence is unavailable. A live test does not guarantee indexing.</div><h2>Confirmed findings</h2>{issueblocks or '<p>No evidence-backed issues recorded in this report.</p>'}{coverage}{ticketsection}<h2>All 30 checks</h2><div class="tablewrap"><table><thead><tr>{''.join('<th>'+esc(x)+'</th>' for x in rows[0][:9])}</tr></thead><tbody>{rhtml}</tbody></table></div><p class="muted small">Prepared with JavaScript SEO Audit Skill by Angie Perperidou. Verify live findings before development changes.</p></main>{'<script>'+COPY_JS+'</script>' if tickets else ''}</body></html>'''
    (out/'JS_SEO_Audit_Report.html').write_text(htmlpage,encoding='utf-8')
    ticketparts=['# Developer tickets','',f'Website: {site}','', 'Tickets below are for evidence-backed issues only. Do not copy fictional examples as real findings.','']
    for _,t,fields in tickets:
        ticketparts += [f'## {t}',*(f'**{k}:** {v}' for k,v in fields),'','---','']
    (out/'JS_SEO_Developer_Tickets.md').write_text('\n'.join(ticketparts),encoding='utf-8')
    (out/'audit_normalized.json').write_text(json.dumps({**d,'checks':checks},ensure_ascii=False,indent=2),encoding='utf-8')
    print('Created:',*[str(out/p) for p in ['JS_SEO_Audit_Results.xlsx','JS_SEO_Audit_Report.html','JS_SEO_Developer_Tickets.md']],sep='\n - ')

def main():
 p=argparse.ArgumentParser();p.add_argument('audit_json');p.add_argument('--out',default='audit-results');args=p.parse_args()
 d=json.loads(pathlib.Path(args.audit_json).read_text(encoding='utf-8'));build(d,pathlib.Path(args.out))
if __name__=='__main__':main()

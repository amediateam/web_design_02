import json,collections
from pathlib import Path
out=Path('audit-output');out.mkdir(exist_ok=True)
rows=[]
for p in sorted(Path('lh').rglob('*.json')):
    try:d=json.loads(p.read_text())
    except Exception:continue
    if not isinstance(d,dict) or 'audits' not in d or 'lighthouseVersion' not in d:continue
    a=d['audits'];route=d.get('finalDisplayedUrl',d.get('finalUrl'))
    keys=['largest-contentful-paint-element','lcp-breakdown','lcp-discovery-insight','network-dependency-tree-insight','critical-request-chains','render-blocking-resources','render-blocking-insight','network-requests','mainthread-work-breakdown','bootup-time','unused-javascript','unused-css-rules']
    r={'file':str(p),'url':route,'lcp':a['largest-contentful-paint']['numericValue'],'audits':{k:a[k] for k in keys if k in a}}
    rows.append(r)
groups=collections.defaultdict(list)
for r in rows:groups[str(Path(r['file']).parent)].append(r)
for k,v in groups.items():
    b=[x for x in v if 'baseline' in x['file']]
    if not b:continue
    x=sorted(b,key=lambda x:x['lcp'])[len(b)//2]
    a=x['audits']
    print('V8_LH_CHAIN',json.dumps({'group':k,'file':x['file'],'lcp':x['lcp'],'audits':{k:{'display':v.get('displayValue'),'details':v.get('details',{})} for k,v in a.items() if k in ['largest-contentful-paint-element','lcp-breakdown','lcp-discovery-insight','network-dependency-tree-insight','critical-request-chains','render-blocking-resources','render-blocking-insight']}})[:14000],flush=True)
(out/'lighthouse-chain.json').write_text(json.dumps(rows,indent=2))
print('V8_LH_COUNT',json.dumps({'reports':len(rows),'groups':len(groups)}),flush=True)
if len(rows)!=60:raise SystemExit('Expected all 60 V7 raw reports')

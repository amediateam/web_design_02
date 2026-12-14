import json,collections,hashlib
from pathlib import Path
out=Path('audit-output');out.mkdir(exist_ok=True)
reports=[];runtime={};violations=[];seo=[];pages=[]
for p in Path('browser-artifacts').rglob('full-page-report.json'):
    d=json.loads(p.read_text());s=d['summary'];reports.append(s)
    for url,rec in d['runtime'].items():
        old=runtime.setdefault(url,{'hashes':[],'routes':[],'configs':[]})
        if rec['sha256'] not in old['hashes']:old['hashes'].append(rec['sha256'])
        for r in rec['routes']:
            if r not in old['routes']:old['routes'].append(r)
        old['configs'].append([s['engine'],s['theme'],s['viewport']])
    for row in d['pages']:
        a,b=row['production'],row['local']
        pages.append({'engine':s['engine'],'theme':s['theme'],'viewport':s['viewport'],'path':row['path'],'raw':row.get('raw'),'normalized':row.get('normalized'),'status':[a.get('status'),b.get('status')],'errors':[a.get('error'),b.get('error')]})
        if 'axe'in b:
            for v in b['axe']['violations']:violations.append({'path':row['path'],**v})
            seo.append({'path':row['path'],'title':b.get('title'),'description':b.get('description'),'canonical':b.get('canonical'),'h1':b.get('h1'),'jsonld':b.get('jsonld'),'lang':b.get('lang'),'broken_images':b.get('broken_images')})
summary={'configurations':len(reports),'pairs':sum(s['pairs'] for s in reports),'http200_pairs':sum(s['http200_pairs'] for s in reports),'raw_exact':sum(s['raw_exact'] for s in reports),'raw_le1pct':sum(s['raw_le1pct'] for s in reports),'normalized_pairs':sum(s['normalized_pairs'] for s in reports),'normalized_exact':sum(s['normalized_exact'] for s in reports),'normalized_le1pct':sum(s['normalized_le1pct'] for s in reports),'local_page_errors':sum(s['local_page_errors'] for s in reports),'prod_page_errors':sum(s['prod_page_errors'] for s in reports),'action_errors':sum(s['action_errors'] for s in reports),'axe_rule_page_instances':len(violations),'axe_rules':dict(collections.Counter(v['id'] for v in violations)),'axe_impacts':dict(collections.Counter(v['impact'] for v in violations)),'axe_pages_with_violations':len(set(v['path'] for v in violations)),'runtime_production_js':sum(k.startswith('https:') and k.endswith('.js') for k in runtime),'runtime_local_js':sum(k.startswith('http:') and k.endswith('.js') for k in runtime),'runtime_production_css':sum(k.startswith('https:') and k.endswith('.css') for k in runtime),'runtime_local_css':sum(k.startswith('http:') and k.endswith('.css') for k in runtime),'runtime_urls_with_hash_changes':sum(len(v['hashes'])>1 for v in runtime.values())}
(out/'aggregate.json').write_text(json.dumps({'summary':summary,'configs':reports,'pages':pages,'runtime':runtime,'violations':violations,'seo':seo},indent=2))
print('AGGREGATE',json.dumps(summary),flush=True)
for v in violations:print('AXE_FINDING',json.dumps({'path':v['path'],'rule':v['id'],'impact':v['impact'],'nodes':len(v['nodes']),'sample_target':v['nodes'][0]['target'] if v['nodes'] else []}),flush=True)
for r in seo:print('SEO_CASE',json.dumps({'path':r['path'],'title':bool(r['title']),'description':bool(r['description']),'canonical':r['canonical'],'h1_count':len(r['h1'] or []),'jsonld_count':len(r['jsonld'] or []),'invalid_jsonld':sum(not x for x in r['jsonld'] or []),'lang':r['lang'],'broken_images':len(r['broken_images'] or [])}),flush=True)
if len(reports)!=5:raise SystemExit(1)

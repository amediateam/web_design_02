import json,collections
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
base='http://127.0.0.1:3000'
packs=['doodles','blocks','profiles','bloom','stamps','pixels']
paths=['/','/docs','/docs/boring-avatars-alternative','/library',*['/library/'+p for p in packs],'/sponsor',*['/sponsor/checkout/'+p for p in ['title',*packs]]]
rows=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for path in paths:
        c=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce',service_workers='block')
        c.route('https://**/*',lambda r:r.abort())
        page=c.new_page();resources={}
        def response(r):
            u=urlparse(r.url)
            if u.netloc==urlparse(base).netloc and u.path.endswith(('.js','.css')) and r.status==200:
                try:resources[u.path]=len(r.body())
                except Exception:pass
        page.on('response',response)
        page.goto(base+path,wait_until='load');page.wait_for_timeout(1000)
        data=page.evaluate("""()=>({elements:document.querySelectorAll('*').length,svg:document.querySelectorAll('svg').length,svgNodes:document.querySelectorAll('svg *').length,avatars:[...document.querySelectorAll('svg[data-wf-id]')].map(x=>({id:x.dataset.wfId,pack:x.dataset.wfPack,motion:x.dataset.wfMotion,interactive:x.dataset.wfInteractive,nodes:x.querySelectorAll('*').length})),styles:[...document.styleSheets].map(x=>({href:x.href,ruleCount:x.cssRules.length})),inlineStyles:[...document.querySelectorAll('style')].map(x=>x.textContent.length)})""")
        rec={'route':path,'resources':resources,'dom':data};rows.append(rec)
        print('V7_ARCH',json.dumps({'route':path,'elements':data['elements'],'svg':data['svg'],'svg_nodes':data['svgNodes'],'avatar_instances':len(data['avatars']),'avatar_ids':len(set(x['id'] for x in data['avatars'])),'motion':dict(collections.Counter(x['motion'] for x in data['avatars'])),'js_bytes':sum(v for k,v in resources.items() if k.endswith('.js')),'css_bytes':sum(v for k,v in resources.items() if k.endswith('.css')),'chunks':list(resources)}),flush=True)
        c.close()
    b.close()
membership=collections.defaultdict(list)
for r in rows:
    for chunk in r['resources']:membership[chunk].append(r['route'])
(out/'architecture.json').write_text(json.dumps({'routes':rows,'chunk_membership':dict(membership)},indent=2))
print('V7_CHUNKS',json.dumps({'routes':len(rows),'js_chunks':sum(x.endswith('.js') for x in membership),'css_chunks':sum(x.endswith('.css') for x in membership),'shared_all':sum(len(v)==len(rows) for v in membership.values()),'route_specific':sum(len(v)==1 for v in membership.values())}),flush=True)

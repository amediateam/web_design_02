import os,json,hashlib,re,shutil,io
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
engine=os.environ['ENGINE'];theme=os.environ['THEME'];W,H=map(int,os.environ['VIEWPORT'].split('x'))
out=Path('audit-output');out.mkdir(exist_ok=True)
remote='https://winkfold.akoder.xyz';local='http://127.0.0.1:3000'
packs=['doodles','blocks','profiles','bloom','stamps','pixels']
paths=['/','/docs','/docs/boring-avatars-alternative','/library',*['/library/'+p for p in packs],'/sponsor',*['/sponsor/checkout/'+p for p in ['title',*packs]]]
runtime={};rows=[]
axe=os.environ.get('AXE_PATH')
def compare(x,y,name):
    a=Image.open(x).convert('RGB');b=Image.open(y).convert('RGB')
    w=max(a.width,b.width);h=max(a.height,b.height)
    aa=Image.new('RGB',(w,h),(255,0,255));bb=aa.copy();aa.paste(a);bb.paste(b)
    diff=ImageChops.difference(aa,bb)
    r,g,bl=diff.split();m=ImageChops.lighter(ImageChops.lighter(r,g),bl);hist=m.histogram()
    diff.save(out/(name+'.png'))
    return {'sizes':[list(a.size),list(b.size)],'diff_pct':round(100*sum(hist[1:])/(w*h),5),'diff_gt16_pct':round(100*sum(hist[17:])/(w*h),5)}
def observe(browser,base,path,tag):
    ctx=browser.new_context(viewport={'width':W,'height':H},device_scale_factor=1,color_scheme=theme,reduced_motion='reduce',locale='en-US',timezone_id='UTC',service_workers='block')
    def route(r):
        u=urlparse(r.request.url)
        if r.request.method not in ('GET','HEAD') or (u.scheme in ('http','https') and u.netloc!=urlparse(base).netloc):r.abort()
        else:r.continue_()
    ctx.route('**/*',route);ctx.add_init_script("try { localStorage.setItem('theme', "+json.dumps(theme)+") } catch(e){}")
    page=ctx.new_page();errors=[];bad=[];resources={}
    def resp(r):
        u=urlparse(r.url)
        if u.netloc!=urlparse(base).netloc:return
        if r.status>=400:bad.append([u.path,r.status])
        if r.status==200 and u.path.endswith(('.js','.css')):
            try:
                body=r.body();h=hashlib.sha256(body).hexdigest();resources[u.path]=h
                rec=runtime.setdefault(base+u.path,{'sha256':h,'bytes':len(body),'routes':[]})
                if path not in rec['routes']:rec['routes'].append(path)
                if u.path.endswith('.js') and engine=='chromium' and W==1440 and theme=='light':
                    folder=out/'runtime-js'/('production' if base==remote else 'local');folder.mkdir(parents=True,exist_ok=True)
                    (folder/(h+'.js')).write_bytes(body)
            except Exception:pass
    page.on('response',resp);page.on('pageerror',lambda e:errors.append(str(e)))
    result={'path':path}
    try:
        r=page.goto(base+path,wait_until='domcontentloaded',timeout=30000)
        page.evaluate('document.fonts.ready')
        # Exercise below-fold lazy loading by scrolling before full-page capture.
        page.evaluate("""async()=>{const h=document.documentElement.scrollHeight;for(let y=0;y<h;y+=Math.max(500,innerHeight-50)){scrollTo(0,y);await new Promise(r=>setTimeout(r,25))}scrollTo(0,0)}""")
        page.wait_for_timeout(350)
        result['status']=r.status if r else None
        result.update(page.evaluate("""()=>({title:document.title,description:document.querySelector('meta[name=description]')?.content||'',canonical:document.querySelector('link[rel=canonical]')?.href||'',h1:[...document.querySelectorAll('h1')].map(e=>e.innerText),jsonld:[...document.querySelectorAll('script[type="application/ld+json"]')].map(e=>{try{return !!JSON.parse(e.textContent)}catch{return false}}),height:document.documentElement.scrollHeight,width:document.documentElement.scrollWidth,broken_images:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.getAttribute('src')),lang:document.documentElement.lang})"""))
        raw=out/(tag+'-raw.png');page.screenshot(path=str(raw),full_page=True,animations='disabled',timeout=30000);result['raw']=raw.name
        if path not in ['/sponsor','/sponsor/checkout/title']:
            # Only a comparison view, not a claim of equivalent server data. Collapse known dynamic sponsor slots and star counter on both.
            page.add_style_tag(content='.wf-nav-github-value,.wf-hero-sponsor,.wf-docs-intro-sponsor,.wf-sponsor-block{visibility:hidden!important} .wf-hero-sponsor,.wf-docs-intro-sponsor,.wf-sponsor-block{display:none!important}')
            page.evaluate("""()=>{const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=walker.nextNode()){if(n.nodeValue.includes('https://winkfold.akoder.xyz/api/')||n.nodeValue.includes('http://127.0.0.1:3000/api/'))n.nodeValue=n.nodeValue.replaceAll('https://winkfold.akoder.xyz/api/','https://example.invalid/api/').replaceAll('http://127.0.0.1:3000/api/','https://example.invalid/api/')}}""")
            norm=out/(tag+'-normalized.png');page.screenshot(path=str(norm),full_page=True,animations='disabled',timeout=30000);result['normalized']=norm.name
        # Axe on actual unmodified local page, in a separate reload.
        if axe and engine=='chromium' and W==1440 and theme=='light' and base==local:
            page.reload(wait_until='domcontentloaded');page.evaluate('document.fonts.ready');page.add_script_tag(path=axe)
            result['axe']=page.evaluate("""async()=>{const a=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return {violations:a.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})),passes:a.passes.length,incomplete:a.incomplete.length}}""")
        if path=='/docs':
            d=page.locator('.wf-docs-faq-item').first
            if d.count():d.locator('summary').click(timeout=5000);result['faq']=d.evaluate('(e)=>e.open')
        if path=='/library':
            page.get_by_role('textbox',name='Avatar name').fill('Acceptance QA',timeout=5000)
            page.locator('.wf-lib-avatar-trigger').first.click(timeout=5000)
            dialog=page.get_by_role('dialog').first;dialog.wait_for(timeout=5000);result['inspector']=True
            page.keyboard.press('Escape');dialog.wait_for(state='hidden',timeout=5000);result['inspector_closed']=True
        if path=='/':
            page.locator('.wf-nav-theme').click(timeout=5000);page.wait_for_timeout(250);result['theme_toggle']=page.evaluate('document.documentElement.classList.contains("dark")')==(theme=='light')
    except Exception as e:result['error']=str(e)[:500]
    result.update(page_errors=errors,failed_http=bad,resource_count=len(resources));ctx.close();return result
with sync_playwright() as p:
    bt=getattr(p,engine);browser=bt.launch(headless=True)
    for i,path in enumerate(paths):
        a=observe(browser,remote,path,f'{i:02d}-production');b=observe(browser,local,path,f'{i:02d}-local')
        item={'path':path,'production':a,'local':b}
        for kind in ['raw','normalized']:
            if a.get(kind) and b.get(kind):item[kind]=compare(out/a[kind],out/b[kind],f'{i:02d}-{kind}-diff')
        rows.append(item)
        print('FULL_PAGE',json.dumps({'path':path,'status':[a.get('status'),b.get('status')],'raw':item.get('raw'),'normalized':item.get('normalized'),'page_errors':[len(a['page_errors']),len(b['page_errors'])],'errors':[a.get('error'),b.get('error')],'axe_rules':len(b.get('axe',{}).get('violations',[])),'seo':{'h1':b.get('h1'),'canonical':b.get('canonical'),'description':bool(b.get('description')),'jsonld':b.get('jsonld')}}),flush=True)
    browser.close()
summary={'engine':engine,'theme':theme,'viewport':[W,H],'pairs':len(rows),'http200_pairs':sum(r['production'].get('status')==r['local'].get('status')==200 for r in rows),'raw_pairs':sum('raw'in r for r in rows),'normalized_pairs':sum('normalized'in r for r in rows),'raw_exact':sum(r.get('raw',{}).get('diff_pct')==0 for r in rows),'normalized_exact':sum(r.get('normalized',{}).get('diff_pct')==0 for r in rows),'raw_le1pct':sum(r.get('raw',{}).get('diff_gt16_pct',101)<=1 for r in rows),'normalized_le1pct':sum(r.get('normalized',{}).get('diff_gt16_pct',101)<=1 for r in rows),'local_page_errors':sum(len(r['local']['page_errors']) for r in rows),'prod_page_errors':sum(len(r['production']['page_errors']) for r in rows),'action_errors':sum('error'in r[s] for r in rows for s in ('local','production')),'axe_pages':sum('axe'in r['local'] for r in rows),'axe_rule_page_instances':sum(len(r['local'].get('axe',{}).get('violations',[])) for r in rows),'runtime_js_production':sum(k.startswith(remote) and k.endswith('.js') for k in runtime),'runtime_js_local':sum(k.startswith(local) and k.endswith('.js') for k in runtime)}
(out/'full-page-report.json').write_text(json.dumps({'summary':summary,'pages':rows,'runtime':runtime},indent=2));print('FULL_SUMMARY',json.dumps(summary),flush=True)
if summary['http200_pairs']!=len(rows) or summary['local_page_errors'] or summary['action_errors']:raise SystemExit(1)

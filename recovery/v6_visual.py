import os,sys,json,hashlib,time,io
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
mode=os.environ.get('MODE','final');engine=os.environ.get('ENGINE','all')
out=Path('audit-output');out.mkdir(exist_ok=True)
packs=['doodles','blocks','profiles','bloom','stamps','pixels']
allpaths=['/','/docs','/docs/boring-avatars-alternative','/library',*['/library/'+p for p in packs],'/sponsor',*['/sponsor/checkout/'+p for p in ['title',*packs]]]
paths={'physics':['/'],'svg':['/docs','/library'],'docs':['/docs','/library'],'css':['/library'],'final':allpaths}[mode]
configs=[('chromium',1440,900,'light'),('chromium',390,844,'dark'),('firefox',1440,900,'light'),('webkit',390,844,'light')]
if mode=='final':configs=[('chromium',1440,900,'light'),('chromium',1440,900,'dark'),('chromium',390,844,'light'),('chromium',390,844,'dark'),('firefox',1440,900,'light'),('webkit',1440,900,'light')]
if engine!='all':configs=[v for v in configs if v[0]==engine]
if os.environ.get('V5_PATHS'):paths=os.environ['V5_PATHS'].split(',')
STABILIZE=True
axe=Path(os.environ['AXE_PATH']).read_text();rows=[];actions=[]
def route_for(base):
    def handle(r):
        u=urlparse(r.request.url)
        if r.request.method not in ('GET','HEAD') or (u.scheme in ('http','https') and u.netloc!=urlparse(base).netloc):r.abort()
        else:r.continue_()
    return handle
def new_context(browser,base,w,h,theme,motion='reduce'):
    c=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=1,color_scheme=theme,reduced_motion=motion,locale='en-US',timezone_id='UTC',service_workers='block')
    if STABILIZE:
        # Keep same-origin HTTP requests on the native browser network stack.
        c.route('https://**/*',route_for(base))
    else:c.route('**/*',route_for(base))
    c.add_init_script("let seed=123456789;Math.random=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};try{localStorage.setItem('theme',"+json.dumps(theme)+")}catch(e){}")
    return c
def observe(browser,base,path,tag,w,h,theme,is_candidate):
    ctx=new_context(browser,base,w,h,theme);page=ctx.new_page();errs=[];csp=[];bad=[];resources={}
    page.on('pageerror',lambda e:errs.append(str(e)))
    page.on('console',lambda m:csp.append(m.text) if 'Content Security Policy' in m.text or 'violates the following' in m.text else None)
    def response(r):
        u=urlparse(r.url)
        if u.netloc==urlparse(base).netloc and r.status>=400:bad.append([u.path,r.status])
        if u.netloc==urlparse(base).netloc and r.status==200 and u.path.endswith(('.js','.css')):
            try:resources[u.path]=len(r.body())
            except Exception:pass
    page.on('response',response);rec={}
    try:
        r=page.goto(base+path,wait_until='domcontentloaded',timeout=30000)
        page.evaluate("Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,2500))])")
        if path=='/':page.locator('.physics-field[data-ready]').wait_for(timeout=10000)
        page.evaluate("""async()=>{const h=Math.min(document.documentElement.scrollHeight,40000);for(let y=0;y<h;y+=Math.max(400,innerHeight-50)){scrollTo(0,y);await new Promise(r=>setTimeout(r,15))}scrollTo(0,0)}""")
        page.wait_for_timeout(300)
        if STABILIZE:
            page.evaluate("Promise.race([Promise.allSettled([...document.images].filter(i=>i.currentSrc).map(i=>i.decode())),new Promise(r=>setTimeout(r,3000))])")
            page.evaluate("Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,2500))])")
            page.wait_for_timeout(500)
        rec['status']=r.status
        rec.update(page.evaluate("""()=>({width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,h1:document.querySelector('h1')?.innerText||'',text:document.querySelector('main')?.innerText.replace(/https?:\\/\\/127\\.0\\.0\\.1:300[01]/g,'http://local.invalid').replace(/\\s+/g,' ').trim()||'',svg:document.querySelectorAll('main svg').length,cards:document.querySelectorAll('[data-avatar-card]').length,broken_images:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.getAttribute('src')),robots:document.querySelector('meta[name=robots]')?.content||'',canonical:document.querySelector('link[rel=canonical]')?.href||''})"""))
        # SVG can decode correctly with no intrinsic dimensions in Firefox.
        # Check actual decode promises; preserve naturalWidth-only observations as diagnostic evidence.
        rec['zero_intrinsic']=rec['broken_images']
        rec['image_decode']=page.evaluate("""async()=>{const images=[...document.images].filter(i=>i.currentSrc);return await Promise.all(images.map(async i=>{const src=i.currentSrc;let ok=false,error=null;try{await Promise.race([i.decode(),new Promise((_,reject)=>setTimeout(()=>reject(Error('decode timeout')),4000))]);ok=true}catch(e){error=String(e)}return {src,ok,error,naturalWidth:i.naturalWidth,naturalHeight:i.naturalHeight,changed:src!==i.currentSrc}}))}""")
        rec['broken_images']=[i for i in rec['image_decode'] if not i['ok'] and not i['changed']]
        rec['headers']=all(r.headers.get(k) for k in ['content-security-policy','x-frame-options','x-content-type-options','referrer-policy','permissions-policy','strict-transport-security'])
        file=out/(tag+'.png');page.screenshot(path=str(file),full_page=True,animations='disabled',timeout=30000);rec['image']=file.name
        if is_candidate:
            page.evaluate(axe);rec['axe']=page.evaluate("""async()=>{let a=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return a.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>n.target)}))}""")
            if path=='/docs':
                d=page.locator('.wf-docs-faq-item').first;d.locator('summary').click();assert d.evaluate('(e)=>e.open')
            if path=='/library':
                assert rec['cards']==118
                page.get_by_role('textbox',name='Avatar name').fill('RC1 Regression QA')
                page.locator('.wf-lib-avatar-trigger').first.click(timeout=8000)
                d=page.get_by_role('dialog').first;d.wait_for(timeout=8000);page.keyboard.press('Escape');d.wait_for(state='hidden',timeout=8000)
                # Every pack card and keyboard-accessible shape switch remains available.
                page.locator('.wf-lib-shape-pill').last.click();assert page.locator('.wf-lib-shape-pill').last.get_attribute('data-active')=='true'
                page.locator('[data-avatar-card]').last.scroll_into_view_if_needed();page.locator('[data-avatar-card]').last.locator('.wf-lib-avatar-trigger').click();d.wait_for(timeout=8000);page.keyboard.press('Escape');d.wait_for(state='hidden',timeout=8000)
            if path=='/':
                btn=page.locator('.wf-inline-face');old=btn.get_attribute('aria-label');btn.click();page.wait_for_function("(old)=>document.querySelector('.wf-inline-face')?.getAttribute('aria-label')!==old",arg=old)
                page.locator('.wf-nav-theme').click();page.wait_for_timeout(250);assert page.evaluate('document.documentElement.classList.contains("dark")')==(theme=='light')
            rec['actions_pass']=True
    except Exception as e:rec['error']=str(e)[:800]
    rec.update(page_errors=errs,csp_errors=csp,failed_http=bad,js_bytes=sum(v for k,v in resources.items() if k.endswith('.js')),css_bytes=sum(v for k,v in resources.items() if k.endswith('.css')))
    ctx.close();return rec
def diff(a,b,tag):
    x=Image.open(out/a).convert('RGB');y=Image.open(out/b).convert('RGB');w,h=max(x.width,y.width),max(x.height,y.height)
    aa=Image.new('RGB',(w,h),(255,0,255));bb=aa.copy();aa.paste(x);bb.paste(y)
    d=ImageChops.difference(aa,bb);r,g,bl=d.split();m=ImageChops.lighter(ImageChops.lighter(r,g),bl);hist=m.histogram()
    d.save(out/(tag+'-diff.png'));return {'sizes':[list(x.size),list(y.size)],'exact':sum(hist[1:])==0,'gt16_pct':round(100*sum(hist[17:])/(w*h),6)}
def physics_action(browser,base,w,h,theme):
    c=new_context(browser,base,w,h,theme,'no-preference');p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));r={}
    try:
        p.goto(base+'/',wait_until='domcontentloaded');p.locator('.physics-field[data-ready]').wait_for(timeout=10000);p.wait_for_timeout(2500)
        btn=p.locator('.wf-inline-face');old=btn.get_attribute('aria-label');before=p.locator('.field-piece.is-inline-launch').count()
        btn.click();p.wait_for_function("(old)=>document.querySelector('.wf-inline-face')?.getAttribute('aria-label')!==old",arg=old)
        p.wait_for_function("(n)=>document.querySelectorAll('.field-piece.is-inline-launch').length>n",arg=before,timeout=5000)
        r['toss']=True
        # Real pointer events, inspect active grab before release and changed transform.
        p.wait_for_timeout(1200)
        piece=p.locator('.field-piece:not(.is-spawned)').filter(visible=True).first
        box=piece.bounding_box();x=box['x']+box['width']/2;y=box['y']+box['height']/2
        if not(0<x<w and 0<y<h):raise RuntimeError('chosen piece not in viewport')
        p.mouse.move(x,y);p.mouse.down();p.mouse.move(min(w-20,x+40),max(20,y-60),steps=6)
        r['grabbed']=p.locator('.field-piece[data-grabbed]').count()>0;p.mouse.up()
        assert r['grabbed'];r['pass']=True
    except Exception as e:r['error']=str(e)[:500]
    r['page_errors']=errors;c.close();return r
with sync_playwright() as p:
    for eng,w,h,theme in configs:
        browser=getattr(p,eng).launch(headless=True)
        for i,path in enumerate(paths):
            tag=f'{eng}-{w}-{theme}-{i:02d}'
            a=observe(browser,'http://127.0.0.1:3000',path,tag+'-base',w,h,theme,False)
            b=observe(browser,'http://127.0.0.1:3001',path,tag+'-candidate',w,h,theme,True)
            item={'engine':eng,'viewport':[w,h],'theme':theme,'path':path,'base':a,'candidate':b}
            if a.get('image') and b.get('image'):item['diff']=diff(a['image'],b['image'],tag)
            item['functional_pass']=a.get('status')==b.get('status')==200 and bool(a.get('h1')) and a.get('h1')==b.get('h1') and a.get('text')==b.get('text') and a.get('cards')==b.get('cards') and b.get('width',99999)<=w+1 and b.get('headers') and b.get('actions_pass') and 'axe'in b and not b['axe'] and not any(x.get('error') or x['page_errors'] or x['csp_errors'] or x['failed_http'] or x.get('broken_images') for x in [a,b]) and (not path.startswith('/sponsor/checkout/') or 'noindex'in b.get('robots',''))
            item['visual_pass']=item.get('diff',{}).get('gt16_pct',101)<=1 and item.get('diff',{}).get('sizes',[0,1])[0]==item.get('diff',{}).get('sizes',[0,1])[1]
            rows.append(item)
            print('V6_VISUAL_CASE',json.dumps({'engine':eng,'viewport':[w,h],'theme':theme,'path':path,'pass':item['functional_pass'],'visual_pass':item['visual_pass'],'diff':item.get('diff'),'errors':[a.get('error'),b.get('error')],'page_errors':[a['page_errors'],b['page_errors']],'csp':[a['csp_errors'],b['csp_errors']],'axe':b.get('axe'),'text_equal':a.get('text')==b.get('text'),'bytes':[a['js_bytes'],b['js_bytes'],a['css_bytes'],b['css_bytes']]}),flush=True)
        if mode in ['physics','final']:
            for side,base in [('baseline','http://127.0.0.1:3000'),('candidate','http://127.0.0.1:3001')]:
                r=physics_action(browser,base,w,h,theme);r.update(engine=eng,viewport=[w,h],theme=theme,side=side);actions.append(r);print('V6_PHYSICS',json.dumps(r),flush=True)
        browser.close()
summary={'mode':mode,'pairs':len(rows),'functional_pass':sum(bool(r['functional_pass']) for r in rows),'visual_pass':sum(r['visual_pass'] for r in rows),'exact':sum(r.get('diff',{}).get('exact',False) for r in rows),'physics_cases':len(actions),'physics_pass':sum(r.get('pass',False) and not r['page_errors'] for r in actions)}
(out/'v6-visual.json').write_text(json.dumps({'summary':summary,'rows':rows,'physics':actions},indent=2));print('V6_VISUAL_SUMMARY',json.dumps(summary),flush=True)
if not rows or summary['functional_pass']!=len(rows) or summary['visual_pass']!=len(rows) or summary['physics_pass']!=len(actions):raise SystemExit(1)

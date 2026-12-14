import os,json,hashlib,io,re,shutil
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
W,H=map(int,os.environ['VIEWPORT'].split('x'))
theme=os.environ['THEME']
out=Path('audit-output');out.mkdir(exist_ok=True)
remote='https://winkfold.akoder.xyz';local='http://127.0.0.1:3000'
packs=['doodles','blocks','profiles','bloom','stamps','pixels']
paths=['/','/docs','/docs/boring-avatars-alternative','/library',*['/library/'+p for p in packs],'/sponsor',*['/sponsor/checkout/'+p for p in ['title',*packs]]]
rows=[]; assets={}; failures=[]
def observe(page,base,path,tag):
    errors=[];bad=[]; resources=set()
    def response(r):
        u=urlparse(r.url)
        if u.netloc==urlparse(base).netloc:
            if r.status>=400: bad.append([u.path,r.status])
            if re.search(r'\.(js|css|woff2?|svg|png|webp|mp3)$',u.path):
                resources.add(u.path)
                if u.path.endswith(('.js','.css')) and r.status==200:
                    try: assets[base+u.path]=hashlib.sha256(r.body()).hexdigest()
                    except Exception: pass
    page.on('response',response);page.on('pageerror',lambda e:errors.append(str(e)))
    result={'path':path,'side':tag}
    try:
        r=page.goto(base+path,wait_until='domcontentloaded',timeout=30000)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(550)
        result.update(status=r.status if r else None,final_url=page.url)
        result.update(page.evaluate("""() => ({title:document.title,h1:[...document.querySelectorAll('h1')].map(x=>x.innerText),body_text:document.body.innerText.replace(/\\s+/g,' ').trim(),width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,viewport:innerWidth,theme:document.documentElement.className,fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family),svg:document.querySelectorAll('svg').length,canvas:document.querySelectorAll('canvas').length,broken_images:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.getAttribute('src')),links:document.querySelectorAll('a').length,animations:document.getAnimations().length})"""))
        result['body_text_hash']=hashlib.sha256(result.pop('body_text').encode()).hexdigest()
        png=page.screenshot(animations='disabled',timeout=20000)
        (out/(tag+'.png')).write_bytes(png)
        result['screenshot']=tag+'.png'
        if path=='/docs':
            detail=page.locator('.wf-docs-faq-item').first
            if detail.count():
                detail.locator('summary').click(timeout=5000)
                result['faq_open']=detail.evaluate('(e)=>e.open')
        if path=='/library':
            field=page.get_by_role('textbox',name='Avatar name')
            if field.count():
                field.fill('Recovery audit',timeout=5000)
                result['name_changed']=field.input_value()=='Recovery audit'
            trigger=page.locator('.wf-lib-avatar-trigger').first
            if trigger.count():
                trigger.click(timeout=5000)
                dialog=page.get_by_role('dialog').first
                dialog.wait_for(timeout=5000)
                result['inspector_open']=dialog.is_visible()
                close=dialog.get_by_role('button',name='Close dialog')
                if close.count() and close.is_visible(): close.click(timeout=5000)
                else: page.keyboard.press('Escape')
                result['inspector_closed']=not dialog.is_visible() or dialog.wait_for(state='hidden',timeout=5000) is None
        if path=='/':
            btn=page.locator('.wf-nav-theme')
            if btn.count():
                previous=page.evaluate('document.documentElement.className')
                btn.click(timeout=5000)
                page.wait_for_timeout(350)
                result['theme_toggle']=page.evaluate('document.documentElement.className')!=previous
    except Exception as e: result['error']=str(e)[:500]
    result.update(page_errors=errors,failed_http=bad,resources=sorted(resources))
    return result
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('google-chrome') or shutil.which('google-chrome-stable') or shutil.which('chromium'))
    def context(base,reduced='reduce'):
        ctx=browser.new_context(viewport={'width':W,'height':H},device_scale_factor=1,color_scheme=theme,reduced_motion=reduced,locale='en-US',timezone_id='UTC',service_workers='block')
        # Only same-origin GET/HEAD; no checkout submission, analytics or other external writes.
        def route(r):
            u=urlparse(r.request.url)
            if r.request.method not in ('GET','HEAD') or (u.scheme in ('http','https') and u.netloc!=urlparse(base).netloc):r.abort()
            else:r.continue_()
        ctx.route('**/*',route)
        ctx.add_init_script("try { localStorage.setItem('theme', "+json.dumps(theme)+") } catch(e){}")
        return ctx
    for idx,path in enumerate(paths):
        pair=[]
        for base,side in [(remote,'production'),(local,'local')]:
            ctx=context(base); page=ctx.new_page()
            pair.append(observe(page,base,path,f'{idx:02d}-{side}'));ctx.close()
        a,b=pair; item={'path':path,'production':a,'local':b}
        if a.get('screenshot') and b.get('screenshot'):
            x=Image.open(out/a['screenshot']).convert('RGB');y=Image.open(out/b['screenshot']).convert('RGB')
            d=ImageChops.difference(x,y);m=d.convert('RGB')
            # exact pixel difference, and meaningful >16 channel delta (not perceptual similarity)
            hist=[max(px) for px in m.getdata()]
            item['pixel_diff_pct']=round(100*sum(v>0 for v in hist)/len(hist),4)
            item['pixel_diff_gt16_pct']=round(100*sum(v>16 for v in hist)/len(hist),4)
            d.save(out/f'{idx:02d}-diff.png')
        item['text_match']=bool(a.get('body_text_hash') and a.get('body_text_hash')==b.get('body_text_hash'))
        item['status_match']=a.get('status')==b.get('status')==200
        rows.append(item)
        print('PAGE',json.dumps({'path':path,'status':[a.get('status'),b.get('status')],'diff':item.get('pixel_diff_pct'),'diff16':item.get('pixel_diff_gt16_pct'),'text':item['text_match'],'overflow':[a.get('width',0)-W,b.get('width',0)-W],'errors':[len(a.get('page_errors',[])),len(b.get('page_errors',[]))],'action_errors':[a.get('error'),b.get('error')]}),flush=True)
    motion=[]
    for base,side in [(remote,'production'),(local,'local')]:
        ctx=context(base,'no-preference');page=ctx.new_page()
        result={'side':side}
        try:
            page.goto(base+'/',wait_until='domcontentloaded',timeout=30000)
            page.wait_for_timeout(700)
            canvas=page.locator('.wf-hero canvas').first
            result['canvas_present']=canvas.count()>0
            if canvas.count():
                before=canvas.evaluate('(c)=>c.toDataURL()')
                page.wait_for_timeout(500)
                after=canvas.evaluate('(c)=>c.toDataURL()')
                result['canvas_changes_over_time']=before!=after
            button=page.locator('button[aria-label^="Toss "]').first
            if button.count() and button.is_visible():
                button.click(timeout=5000)
                result['toss_click']=True
                page.wait_for_timeout(300)
                if canvas.count():result['canvas_after_toss_changed']=after!=canvas.evaluate('(c)=>c.toDataURL()')
            result['active_animations']=page.evaluate('document.getAnimations().length')
            page.screenshot(path=str(out/(side+'-motion.png')))
        except Exception as e:result['error']=str(e)[:500]
        motion.append(result);ctx.close()
    browser.close()
summary={'viewport':[W,H],'theme':theme,'pairs':len(rows),'status_200_pairs':sum(r['status_match'] for r in rows),'text_matches':sum(r['text_match'] for r in rows),'zero_diff':sum(r.get('pixel_diff_pct')==0 for r in rows),'diff_le_1pct_gt16':sum(r.get('pixel_diff_gt16_pct',101)<=1 for r in rows),'local_overflow':sum(r['local'].get('width',0)>W+1 for r in rows),'production_overflow':sum(r['production'].get('width',0)>W+1 for r in rows),'local_page_errors':sum(len(r['local']['page_errors']) for r in rows),'production_page_errors':sum(len(r['production']['page_errors']) for r in rows),'action_errors':sum('error'in r[s] for r in rows for s in ('local','production')),'motion':motion}
(out/'report.json').write_text(json.dumps({'summary':summary,'pages':rows,'runtime_assets':assets},indent=2))
print('BROWSER_SUMMARY',json.dumps(summary),flush=True)
# A completed report is evidence, not automatic acceptance. Explicit gate for unreachable local pages.
if summary['status_200_pairs']!=len(rows) or summary['local_page_errors'] or summary['action_errors']:raise SystemExit(1)

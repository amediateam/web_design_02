import os,json,hashlib,shutil,urllib.request,urllib.error,re
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
base='http://127.0.0.1:3000';axe=os.environ['AXE_PATH'];theme=os.environ['THEME'];W,H=map(int,os.environ['VIEWPORT'].split('x'))
packs=['doodles','blocks','profiles','bloom','stamps','pixels'];paths=['/','/docs','/docs/boring-avatars-alternative','/library',*['/library/'+p for p in packs],'/sponsor',*['/sponsor/checkout/'+p for p in ['title',*packs]]]
rows=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('google-chrome') or shutil.which('chromium'))
    for i,path in enumerate(paths):
        c=browser.new_context(viewport={'width':W,'height':H},device_scale_factor=1,color_scheme=theme,reduced_motion='reduce',service_workers='block')
        c.route('**/*',lambda r:r.continue_() if r.request.method in ('GET','HEAD') and urlparse(r.request.url).netloc==urlparse(base).netloc else r.abort())
        page=c.new_page();errors=[];csp=[];failed=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:csp.append(m.text) if 'Content Security Policy' in m.text or 'violates the following' in m.text else None)
        page.on('response',lambda r:failed.append([r.url,r.status]) if r.status>=400 and r.url.startswith(base) else None)
        rec={'path':path}
        try:
            r=page.goto(base+path,wait_until='domcontentloaded',timeout=30000)
            page.evaluate('document.fonts.ready');page.wait_for_timeout(500)
            rec['status']=r.status;rec['headers']={k:r.headers.get(k) for k in ['content-security-policy','x-frame-options','x-content-type-options','referrer-policy','permissions-policy','strict-transport-security']}
            rec.update(page.evaluate("""()=>({width:document.documentElement.scrollWidth,viewport:innerWidth,height:document.documentElement.scrollHeight,canonical:document.querySelector('link[rel=canonical]')?.href||'',robots:document.querySelector('meta[name=robots]')?.content||'',h1:document.querySelector('h1')?.innerText||'',overflow:[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1&&getComputedStyle(e).position!=='fixed').slice(0,8).map(e=>[e.tagName,e.className?.baseVal||String(e.className),Math.round(e.getBoundingClientRect().right)])})"""))
            # Run axe on unmodified page; add_script_tag uses a local audit payload, not an application script.
            page.evaluate(Path(axe).read_text())
            rec['axe']=page.evaluate("""async()=>{const a=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return a.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}))}""")
            if W<500:
                # Scroll through below-fold content but bound work even if a lazy region grows.
                page.evaluate("""async()=>{let h=document.documentElement.scrollHeight;for(let y=0;y<Math.min(h,40000);y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,12))}scrollTo(0,0)}""")
                page.screenshot(path=str(out/f'{i:02d}.png'),full_page=True,animations='disabled',timeout=25000)
            if path=='/docs':
                d=page.locator('.wf-docs-faq-item').first;d.locator('summary').click(timeout=5000);rec['faq_open']=d.evaluate('(e)=>e.open')
            if path=='/library':
                page.get_by_role('textbox',name='Avatar name').fill('Regression QA')
                page.locator('.wf-lib-avatar-trigger').first.click(timeout=5000)
                dialog=page.get_by_role('dialog').first;dialog.wait_for(timeout=5000)
                page.keyboard.press('Escape');dialog.wait_for(state='hidden',timeout=5000);rec['inspector_closed']=True
            if path=='/':
                page.locator('.wf-nav-theme').click(timeout=5000);page.wait_for_timeout(300);rec['theme_toggled']=page.evaluate('document.documentElement.classList.contains("dark")')==(theme=='light')
        except Exception as e:rec['error']=str(e)[:800]
        rec.update(page_errors=errors,csp_errors=csp,failed_http=failed);rows.append(rec);c.close()
        print('V4_PAGE',json.dumps({'path':path,'status':rec.get('status'),'overflow':rec.get('width',0)-W,'axe':rec.get('axe'),'error':rec.get('error'),'csp_errors':csp,'page_errors':errors,'failed_http':failed}),flush=True)
    browser.close()
summary={'viewport':[W,H],'theme':theme,'pages':len(rows),'http200':sum(r.get('status')==200 for r in rows),'axe_pages':sum('axe'in r for r in rows),'axe_instances':sum(len(r.get('axe',[])) for r in rows),'overflow_pages':sum(r.get('width',0)>W+1 for r in rows),'page_errors':sum(len(r['page_errors']) for r in rows),'csp_errors':sum(len(r['csp_errors']) for r in rows),'action_errors':sum('error'in r for r in rows),'header_pages':sum(all(r.get('headers',{}).get(k) for k in ['content-security-policy','x-frame-options','x-content-type-options','referrer-policy','permissions-policy','strict-transport-security']) for r in rows),'noindex_checkout':sum('noindex'in r.get('robots','') for r in rows if r['path'].startswith('/sponsor/checkout/'))}
(out/'browser-v4.json').write_text(json.dumps({'summary':summary,'pages':rows},indent=2));print('V4_BROWSER_SUMMARY',json.dumps(summary),flush=True)
if summary['http200']!=18 or summary['axe_pages']!=18 or summary['axe_instances'] or summary['page_errors'] or summary['csp_errors'] or summary['action_errors'] or summary['header_pages']!=18 or summary['noindex_checkout']!=7 or summary['overflow_pages']:raise SystemExit(1)

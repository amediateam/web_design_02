import json,shutil
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
results=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('google-chrome') or shutil.which('google-chrome-stable') or shutil.which('chromium'))
    for theme in ['light','dark']:
        for side,base in [('production','https://winkfold.akoder.xyz'),('local','http://127.0.0.1:3000')]:
            for motion in ['reduce','no-preference']:
                c=browser.new_context(viewport={'width':390,'height':844},device_scale_factor=1,color_scheme=theme,reduced_motion=motion,has_touch=True,is_mobile=True,service_workers='block')
                def route(r):
                    u=urlparse(r.request.url)
                    if r.request.method not in ('GET','HEAD') or (u.scheme in ('http','https') and u.netloc!=urlparse(base).netloc):r.abort()
                    else:r.continue_()
                c.route('**/*',route)
                page=c.new_page()
                rec={'theme':theme,'side':side,'motion':motion}
                try:
                    page.goto(base+'/library',wait_until='domcontentloaded',timeout=30000)
                    page.locator('.wf-lib-avatar-trigger').first.click(timeout=8000)
                    dialog=page.get_by_role('dialog').first;dialog.wait_for(timeout=5000)
                    rec['drawer']=dialog.get_attribute('data-drawer')=='true'
                    rec['desktop_close_absent']=dialog.get_by_role('button',name='Close dialog').count()==0
                    if motion=='reduce':
                        page.keyboard.press('Escape')
                        rec['method']='Escape'
                    else:
                        page.wait_for_timeout(800)
                        handle=dialog.locator('.wf-inspector-drawer-handle-area')
                        box=handle.bounding_box();x=box['x']+box['width']/2;y=box['y']+box['height']/2
                        # Real Chromium touchscreen input through CDP, not a fabricated DOM event.
                        rec['handle_box']=box
                        rec['target']=page.evaluate('([x,y])=>document.elementFromPoint(x,y)?.className',[x,y])
                        rec['touch_action']=handle.evaluate('(e)=>getComputedStyle(e).touchAction')
                        page.evaluate("""() => {window.__wfAuditPointer=[]; for(const type of ['pointerdown','pointermove','pointerup','pointercancel']) document.addEventListener(type,e=>{window.__wfAuditPointer.push([type,e.pointerType,e.clientY,e.target?.className?.baseVal||String(e.target?.className||'')])},true)}""")
                        cdp=c.new_cdp_session(page)
                        cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':1,'force':1}]})
                        for step in range(1,9):
                            cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':min(830,y+step*24),'id':1,'force':1}]});page.wait_for_timeout(25)
                        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
                        rec['method']='touch drag'
                        rec['pointer_events']=page.evaluate('window.__wfAuditPointer')
                    dialog.wait_for(state='hidden',timeout=5000);rec['dismissed']=True
                    page.screenshot(path=str(out/(theme+'-'+side+'-'+motion+'.png')))
                except Exception as e:rec['error']=str(e)[:500]
                results.append(rec);print('MOBILE_CASE',json.dumps(rec),flush=True);c.close()
    browser.close()
summary={'cases':len(results),'dismissed':sum(r.get('dismissed') is True for r in results),'drawer':sum(r.get('drawer') is True for r in results),'errors':sum('error' in r for r in results)}
(out/'mobile.json').write_text(json.dumps({'summary':summary,'cases':results},indent=2));print('MOBILE_SUMMARY',json.dumps(summary),flush=True)
if summary['dismissed']!=summary['cases']:raise SystemExit(1)

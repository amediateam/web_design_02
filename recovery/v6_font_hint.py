import json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
rows=[]
with sync_playwright() as p:
    for eng in ['chromium','firefox','webkit']:
        b=getattr(p,eng).launch()
        for side,port in [('baseline',3000),('candidate',3001)]:
            c=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce')
            c.route('https://**/*',lambda r:r.abort());page=c.new_page()
            page.goto(f'http://127.0.0.1:{port}/docs',wait_until='load')
            page.wait_for_timeout(600)
            before=page.evaluate("""()=>({preloads:[...document.querySelectorAll('link[rel=preload][as=font]')].map(e=>e.href),fonts:performance.getEntriesByType('resource').filter(r=>r.name.includes('caveat_hint')).map(r=>r.name)})""")
            page.evaluate("window.dispatchEvent(new CustomEvent('winkfold:github-star-nudge'))")
            hint=page.locator('.wf-nav-star-hint-text');hint.wait_for(timeout=5000)
            page.evaluate("document.fonts.ready")
            after=hint.evaluate("""e=>({text:e.textContent,font:getComputedStyle(e).fontFamily,loaded:document.fonts.check('600 20px '+getComputedStyle(e).fontFamily.split(',')[0]),fonts:performance.getEntriesByType('resource').filter(r=>r.name.includes('caveat_hint')).map(r=>({url:r.name,bytes:r.encodedBodySize}))})""")
            page.screenshot(path=str(out/f'{eng}-{side}-hint.png'))
            r={'engine':eng,'side':side,'before':before,'after':after,'pass':after['loaded'] and bool(after['fonts']) and after['text']=='Like it? Leave a star' and (side=='baseline' or not before['fonts'])}
            rows.append(r);print('V6_FONT_HINT',json.dumps(r),flush=True);c.close()
        b.close()
(out/'font-hint.json').write_text(json.dumps(rows,indent=2))
if not all(r['pass'] for r in rows):raise SystemExit(1)

import json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    results=[]
    for path in ['/','/docs','/library']:
        c=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce')
        c.route('https://**/*',lambda r:r.abort())
        page=c.new_page();page.goto('http://127.0.0.1:3000'+path,wait_until='load');page.wait_for_timeout(2000)
        if path=='/library':
            page.get_by_role('textbox',name='Avatar name').fill('Profiler QA')
            page.locator('.wf-lib-shape-pill').last.click()
            page.locator('.wf-lib-avatar-trigger').first.click()
            page.get_by_role('dialog').first.wait_for()
            page.keyboard.press('Escape')
        elif path=='/docs':
            page.locator('.wf-docs-faq-item').first.locator('summary').click()
        else:page.locator('.wf-inline-face').click()
        page.wait_for_timeout(700)
        rows=page.evaluate('window.__reactV6 || []')
        r={'route':path,'commits':rows,'mounts':sum(x['phase']=='mount' for x in rows),'updates':sum(x['phase']!='mount' for x in rows),'total_actual_ms':sum(x['actualDuration'] for x in rows),'max_actual_ms':max([x['actualDuration'] for x in rows] or [0])}
        results.append(r);print('V6_REACT_PROFILE',json.dumps(r),flush=True);c.close()
    b.close()
(out/'react-profile.json').write_text(json.dumps(results,indent=2))
if any(not r['commits'] for r in results):raise SystemExit('React profiling callbacks missing')

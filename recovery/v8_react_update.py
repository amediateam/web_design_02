import json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    results=[]
    for path in ['/library','/library/bloom','/library/profiles']:
        c=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce')
        c.route('https://**/*',lambda r:r.abort())
        page=c.new_page();page.goto('http://127.0.0.1:3000'+path,wait_until='load');page.wait_for_timeout(2000)
        phases=[]
        def sample(label,action):
            page.evaluate('window.__reactV6=[]');action();page.wait_for_timeout(700)
            commits=page.evaluate('window.__reactV6 || []');phases.append({'phase':label,'commits':len(commits),'actual_ms':sum(x['actualDuration'] for x in commits),'max_ms':max([x['actualDuration'] for x in commits] or [0])})
        sample('mount-settled',lambda:None)
        if path=='/library':
            sample('name',lambda:page.get_by_role('textbox',name='Avatar name').fill('Profiler QA'))
            sample('shape',lambda:page.locator('.wf-lib-shape-pill').last.click())
            sample('inspector',lambda:page.locator('.wf-lib-avatar-trigger').first.click())
            sample('close',lambda:page.keyboard.press('Escape'))
        else:
            sample('avatar-hover',lambda:page.locator('svg[data-wf-id]').first.hover())
            sample('avatar-click',lambda:page.locator('svg[data-wf-id]').first.click())
        rows=page.evaluate('window.__reactV6 || []')
        r={'route':path,'phases':phases,'commits':rows,'mounts':sum(x['phase']=='mount' for x in rows),'updates':sum(x['phase']!='mount' for x in rows),'total_actual_ms':sum(x['actualDuration'] for x in rows),'max_actual_ms':max([x['actualDuration'] for x in rows] or [0])}
        results.append(r);print('V8_REACT_PROFILE',json.dumps(r),flush=True);c.close()
    b.close()
(out/'react-profile.json').write_text(json.dumps(results,indent=2))
if not any(x['commits'] for r in results for x in r['phases']):raise SystemExit('No React updates observed')

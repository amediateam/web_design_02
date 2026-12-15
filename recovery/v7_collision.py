import json,os
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True);rows=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(390,844),(1440,900)]:
        c=b.new_context(viewport={'width':w,'height':h},reduced_motion='no-preference')
        c.route('https://**/*',lambda r:r.abort());page=c.new_page()
        page.goto('http://127.0.0.1:3000/',wait_until='load')
        page.locator('.physics-field[data-ready]').wait_for(timeout=15000);page.wait_for_timeout(6000)
        page.evaluate('window.__v7Physics.length=0')
        for i in range(5):page.locator('.wf-inline-face').click();page.wait_for_timeout(500)
        page.wait_for_timeout(5000)
        data=page.evaluate('window.__v7Physics')
        r={'viewport':[w,h],'steps':len(data),'update_ms':sum(x['ms'] for x in data),'max_bodies':max((x['bodies'] for x in data),default=0),'max_pairs':max((x['pairs'] for x in data),default=0),'mean_pairs':sum(x['pairs'] for x in data)/max(1,len(data)),'samples':data}
        rows.append(r);print('V7_COLLISIONS',json.dumps({k:v for k,v in r.items() if k!='samples'}),flush=True);c.close()
    b.close()
(out/'collision-workload.json').write_text(json.dumps(rows,indent=2))
if not all(r['steps'] for r in rows):raise SystemExit('Missing physics step samples')

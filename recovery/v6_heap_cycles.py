import json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
rows=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':844},reduced_motion='no-preference')
    c.route('https://**/*',lambda r:r.abort())
    page=c.new_page();cdp=c.new_cdp_session(page);cdp.send('Performance.enable')
    def snapshot(cycle,phase):
        cdp.send('HeapProfiler.collectGarbage')
        heap=cdp.send('Runtime.getHeapUsage')
        dom=cdp.send('Memory.getDOMCounters')
        r={'cycle':cycle,'phase':phase,'heap':heap,'dom':dom,'field_pieces':page.locator('.field-piece').count(),'url':page.url}
        rows.append(r);print('V6_HEAP_CYCLE',json.dumps(r),flush=True)
    page.goto('http://127.0.0.1:3000/',wait_until='load')
    for cycle in range(1,4):
        page.locator('.physics-field[data-ready]').wait_for(timeout=15000);page.wait_for_timeout(6000)
        snapshot(cycle,'settled_before')
        for i in range(5):
            page.locator('.wf-inline-face').click();page.wait_for_timeout(500)
        snapshot(cycle,'after_tosses')
        page.wait_for_timeout(8000);snapshot(cycle,'after_expiry')
        page.locator('a[href="/docs"]:visible').first.click()
        page.wait_for_url('**/docs');page.locator('.physics-field').wait_for(state='detached');page.wait_for_timeout(2500)
        snapshot(cycle,'after_unmount')
        if cycle<3:
            page.go_back(wait_until='domcontentloaded');page.wait_for_url('http://127.0.0.1:3000/')
    c.close();b.close()
(out/'heap-cycles.json').write_text(json.dumps(rows,indent=2))
if len(rows)!=12 or any(r['field_pieces'] for r in rows if r['phase']=='after_unmount'):raise SystemExit(1)

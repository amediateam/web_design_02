import json,os,time
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
mode=os.environ['MODE'];rows=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':844},reduced_motion='no-preference')
    c.route('https://**/*',lambda r:r.abort())
    if mode=='no-physics':
        # Same routes and markup; prevent only dynamic Matter runtime chunk from loading.
        c.route('**/1x_7407rscsbm.js',lambda r:r.abort())
    page=c.new_page();cdp=c.new_cdp_session(page);cdp.send('HeapProfiler.enable')
    blocked=[];page.on('requestfailed',lambda r:blocked.append(r.url))
    def snapshot(cycle,phase,heapfile=False):
        cdp.send('HeapProfiler.collectGarbage')
        r={'mode':mode,'cycle':cycle,'phase':phase,'heap':cdp.send('Runtime.getHeapUsage'),'dom':cdp.send('Memory.getDOMCounters'),'field':page.locator('.field-piece').count(),'url':page.url}
        if heapfile:
            name=f'{mode}-{cycle}-{phase}.heapsnapshot'
            with (out/name).open('w') as f:
                def chunk(e):f.write(e['chunk'])
                cdp.on('HeapProfiler.addHeapSnapshotChunk',chunk)
                cdp.send('HeapProfiler.takeHeapSnapshot',{'reportProgress':False})
                cdp.remove_listener('HeapProfiler.addHeapSnapshotChunk',chunk)
            r['snapshot']=name
        rows.append(r);print('V7_MEMORY',json.dumps(r),flush=True)
    page.goto('http://127.0.0.1:3000/',wait_until='load')
    for cycle in range(1,4):
        page.locator('.physics-field[data-ready]').wait_for(timeout=15000)
        page.wait_for_timeout(6000)
        snapshot(cycle,'home')
        for i in range(5):
            if mode=='toss':page.locator('.wf-inline-face').click()
            page.wait_for_timeout(500)
        page.wait_for_timeout(8000)
        snapshot(cycle,'settled')
        page.locator('a[href="/docs"]:visible').first.click()
        page.wait_for_url('**/docs');page.locator('.physics-field').wait_for(state='detached');page.wait_for_timeout(2500)
        snapshot(cycle,'docs',True)
        if cycle<3:
            page.go_back(wait_until='domcontentloaded');page.wait_for_url('http://127.0.0.1:3000/')
    if mode=='no-physics':assert any('1x_7407rscsbm.js' in x for x in blocked),blocked
    print('V7_CONTROL',json.dumps({'mode':mode,'blocked':blocked,'snapshots':3,'rows':len(rows)}),flush=True)
    c.close();b.close()
(out/'memory.json').write_text(json.dumps(rows,indent=2))

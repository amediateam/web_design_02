import json,time,os
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True);rows=[]
mode=os.environ['MODE']; assert mode in ('locator-wait','locator-count','locator-click')
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':844},reduced_motion='no-preference')
    c.route('https://**/*',lambda r:r.abort())
    page=c.new_page();cdp=c.new_cdp_session(page);cdp.send('HeapProfiler.enable')
    def value(expr):
        r=cdp.send('Runtime.evaluate',{'expression':expr,'returnByValue':True,'awaitPromise':True})
        if r.get('exceptionDetails'):raise RuntimeError(str(r['exceptionDetails']))
        return r['result'].get('value')
    def wait(expr,seconds=20):
        for i in range(seconds*5):
            if value(expr):return
            time.sleep(.2)
        raise RuntimeError('timeout '+expr)
    def snap(cycle,phase):
        cdp.send('HeapProfiler.collectGarbage')
        r={'mode':mode,'cycle':cycle,'phase':phase,'heap':cdp.send('Runtime.getHeapUsage'),'dom':cdp.send('Memory.getDOMCounters'),'field':value("document.querySelectorAll('.field-piece').length")}
        if phase=='docs':
            fn=f'{mode}-{cycle}-docs.heapsnapshot'
            with (out/fn).open('w') as f:
                def chunk(e):f.write(e['chunk'])
                cdp.on('HeapProfiler.addHeapSnapshotChunk',chunk);cdp.send('HeapProfiler.takeHeapSnapshot',{'reportProgress':False});cdp.remove_listener('HeapProfiler.addHeapSnapshotChunk',chunk)
            r['snapshot']=fn
        rows.append(r);print('V7_RAW_CONTROL',json.dumps(r),flush=True)
    page.goto('http://127.0.0.1:3000/',wait_until='load')
    for cycle in range(1,4):
        if mode=='locator-wait':page.locator('.physics-field[data-ready]').wait_for(timeout=20000)
        else:wait("!!document.querySelector('.physics-field[data-ready]')")
        time.sleep(6)
        if mode=='locator-count':page.locator('.field-piece').count()
        snap(cycle,'home');time.sleep(10.5)
        snap(cycle,'settled')
        if mode=='locator-click':
            page.locator('a.wf-library-link[href="/docs"]').click(timeout=10000)
        else:
            # Invoke the same Next Link through a by-value evaluation; no remote ElementHandle.
            # The first run's coordinate click did not reach a visible link at mobile viewport.
            clicked=value("""(()=>{const e=document.querySelector('a.wf-library-link[href="/docs"]');if(!e)return false;e.click();return true})()""")
            assert clicked
        wait("location.pathname==='/docs' && !document.querySelector('.physics-field')")
        if mode=='locator-wait':page.locator('.physics-field').wait_for(state='detached')
        time.sleep(2.5);snap(cycle,'docs')
        if cycle<3:
            if mode=='hard-navigation':page.goto('http://127.0.0.1:3000/',wait_until='load')
            else:page.go_back(wait_until='domcontentloaded')
            wait("location.pathname==='/'")
    c.close();b.close()
(out/'raw-control.json').write_text(json.dumps(rows,indent=2))

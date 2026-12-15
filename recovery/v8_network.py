import json,os,collections
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True);rows=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for path in ['/','/docs','/library','/library/bloom','/library/profiles']:
        c=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce')
        c.route('https://**/*',lambda r:r.abort())
        c.add_init_script("""window.__lcpV8=[];new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lcpV8.push({start:e.startTime,render:e.renderTime,load:e.loadTime,size:e.size,element:e.element?.outerHTML.slice(0,400),url:e.url})}).observe({type:'largest-contentful-paint',buffered:true})""")
        page=c.new_page();cdp=c.new_cdp_session(page);cdp.send('Network.enable');cdp.send('Network.setCacheDisabled',{'cacheDisabled':True})
        requests={}
        def start(e):
            requests[e['requestId']]={'url':e['request']['url'],'type':e.get('type'),'start':e['timestamp'],'initiator':e.get('initiator',{}),'priority':e['request'].get('initialPriority')}
        def response(e):
            if e['requestId'] in requests:requests[e['requestId']].update(status=e['response']['status'],mime=e['response']['mimeType'],timing=e['response'].get('timing'),response=e['timestamp'])
        def finish(e):
            if e['requestId'] in requests:requests[e['requestId']].update(end=e['timestamp'],wire=e['encodedDataLength'])
        cdp.on('Network.requestWillBeSent',start);cdp.on('Network.responseReceived',response);cdp.on('Network.loadingFinished',finish)
        page.goto('http://127.0.0.1:3000'+path,wait_until='load');page.wait_for_timeout(2000)
        data=page.evaluate("""()=>({lcp:window.__lcpV8,nav:performance.getEntriesByType('navigation').map(e=>e.toJSON()),resources:performance.getEntriesByType('resource').map(e=>e.toJSON()),fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family),styles:[...document.styleSheets].map(x=>x.href),dom:document.querySelectorAll('*').length,svgNodes:document.querySelectorAll('svg *').length})""")
        r={'route':path,'data':data,'requests':list(requests.values())};rows.append(r)
        css=[v for v in requests.values() if v.get('mime')=='text/css'];js=[v for v in requests.values() if v.get('type')=='Script']
        print('V8_NETWORK',json.dumps({'route':path,'lcp':data['lcp'][-1:],'dom':data['dom'],'svgNodes':data['svgNodes'],'fonts':data['fonts'],'requests':len(requests),'css':[{k:x.get(k) for k in ['url','priority','wire','start','end']} for x in css],'js_count':len(js),'js_wire':sum(x.get('wire',0) for x in js)}),flush=True);c.close()
    b.close()
(out/'network-chain.json').write_text(json.dumps(rows,indent=2))
if len(rows)!=5 or any(not r['data']['lcp'] for r in rows):raise SystemExit('Missing LCP observation')

import json,collections,time,os
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
base='http://127.0.0.1:3000';summary=[]
def dump(name,data):(out/name).write_text(json.dumps(data,separators=(',',':')))
def cpu_summary(profile):
    nodes={n['id']:n for n in profile.get('nodes',[])};times=collections.Counter()
    for i,d in zip(profile.get('samples',[]),profile.get('timeDeltas',[])):
        f=nodes[i]['callFrame'];times[(f.get('functionName'),f.get('url'),f.get('lineNumber'))]+=d/1000
    return [{'function':k[0],'url':k[1],'line':k[2],'self_ms':round(v,2)} for k,v in times.most_common(20)]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for path in ['/','/docs','/library']:
        label=path.strip('/') or 'home'
        c=browser.new_context(viewport={'width':390,'height':844},device_scale_factor=1,reduced_motion='no-preference')
        c.route('https://**/*',lambda r:r.abort())
        c.add_init_script("""window.__v6={lcp:[],long:[],layout:[]};for(const [type,key] of [['largest-contentful-paint','lcp'],['longtask','long'],['layout-shift','layout']])try{new PerformanceObserver(l=>{for(const e of l.getEntries())window.__v6[key].push({start:e.startTime,duration:e.duration,size:e.size,value:e.value,element:e.element?.tagName,cls:e.element?.className?.baseVal||e.element?.className})}).observe({type,buffered:true})}catch(e){}""")
        page=c.new_page();cdp=c.new_cdp_session(page);cdp.send('Network.enable');cdp.send('Network.setCacheDisabled',{'cacheDisabled':True});cdp.send('Profiler.enable');cdp.send('Profiler.startPreciseCoverage',{'callCount':True,'detailed':True});cdp.send('DOM.enable');cdp.send('CSS.enable');cdp.send('CSS.startRuleUsageTracking');cdp.send('Performance.enable');cdp.send('Profiler.start')
        events=[];cdp.on('Tracing.dataCollected',lambda e:events.extend(e['value']))
        done=[];cdp.on('Tracing.tracingComplete',lambda e:done.append(True))
        cdp.send('Tracing.start',{'categories':'devtools.timeline,v8,blink.user_timing,loading,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'})
        page.goto(base+path,wait_until='load',timeout=30000);page.wait_for_timeout(4500)
        startup=cdp.send('Profiler.stop')['profile'];metrics=cdp.send('Performance.getMetrics')['metrics'];coverage=cdp.send('Profiler.takePreciseCoverage')['result'];css=cdp.send('CSS.stopRuleUsageTracking')['ruleUsage']
        cdp.send('Tracing.end')
        for i in range(100):
            if done:break
            page.wait_for_timeout(100)
        dump(label+'-trace.json',{'traceEvents':events});dump(label+'-startup.cpuprofile',startup);dump(label+'-js-coverage.json',coverage);dump(label+'-css-coverage.json',css)
        dom=page.evaluate("""()=>({elements:document.querySelectorAll('*').length,svg:document.querySelectorAll('svg').length,svgNodes:document.querySelectorAll('svg *').length,paths:document.querySelectorAll('svg path').length,filters:document.querySelectorAll('svg filter').length,cardCount:document.querySelectorAll('[data-avatar-card]').length,fonts:[...document.fonts].map(f=>({family:f.family,status:f.status,weight:f.weight})),fontResources:performance.getEntriesByType('resource').filter(r=>r.name.endsWith('.woff2')).map(r=>({url:r.name,bytes:r.encodedBodySize,start:r.startTime,duration:r.duration})),preloads:[...document.querySelectorAll('link[rel=preload][as=font]')].map(x=>x.href),observations:window.__v6,resources:performance.getEntriesByType('resource').filter(r=>/\\.(js|css)(\\?|$)/.test(r.name)).map(r=>({url:r.name,bytes:r.encodedBodySize,duration:r.duration}))})""")
        # Count used/unused source ranges with innermost coverage semantics (UTF-16 offsets, not transfer bytes).
        cov=[]
        for script in coverage:
            if not script['url'].startswith(base):continue
            ranges=[r for f in script['functions'] for r in f['ranges']]
            ends=sorted(set(x for r in ranges for x in [r['startOffset'],r['endOffset']]))
            used=total=0
            for a,b in zip(ends,ends[1:]):
                enclosing=[r for r in ranges if r['startOffset']<=a and r['endOffset']>=b]
                if not enclosing:continue
                total+=b-a
                if min(enclosing,key=lambda r:r['endOffset']-r['startOffset'])['count']:used+=b-a
            cov.append({'url':script['url'],'covered_units':used,'observed_units':total})
        top=collections.Counter()
        for e in events:
            if e.get('ph')=='X' and e.get('name') in ['RunTask','EvaluateScript','FunctionCall','Layout','UpdateLayoutTree','Paint','V8.GCScavenger','ParseHTML']:top[e['name']]+=e.get('dur',0)/1000
        r={'route':path,'dom':dom,'cpu_top':cpu_summary(startup),'trace_ms':dict(top),'trace_events':len(events),'trace_complete':bool(done),'metrics':{x['name']:x['value'] for x in metrics},'js_coverage':cov,'css_rules':len(css),'css_used_rules':sum(x['used'] for x in css)}
        if path=='/':
            # Runtime CPU and heap snapshots, before and after real pointer interaction.
            page.wait_for_timeout(2000);cdp.send('HeapProfiler.collectGarbage');before=cdp.send('Runtime.getHeapUsage');cdp.send('Profiler.start')
            page.locator('.physics-field[data-ready]').wait_for(timeout=10000)
            for i in range(5):
                page.locator('.wf-inline-face').click();page.wait_for_timeout(500)
            page.wait_for_timeout(5000);runtime=cdp.send('Profiler.stop')['profile'];cdp.send('HeapProfiler.collectGarbage');after=cdp.send('Runtime.getHeapUsage')
            dump('physics-runtime.cpuprofile',runtime);r['physics']={'heap_before':before,'heap_after':after,'cpu_top':cpu_summary(runtime),'field_pieces':page.locator('.field-piece').count(),'tosses':5}
        # React hydration timing is not directly exposed in a production build.
        # Preserve user timing, script CPU, and main-thread trace as proxies, not React commit durations.
        dump(label+'-summary.json',r);summary.append(r)
        print('V6_PROFILE',json.dumps({'route':path,'elements':dom['elements'],'svg':dom['svg'],'svg_nodes':dom['svgNodes'],'paths':dom['paths'],'fonts':dom['fontResources'],'preloads':dom['preloads'],'lcp':dom['observations']['lcp'][-1:] ,'long_tasks':len(dom['observations']['long']),'trace_ms':r['trace_ms'],'trace_events':r['trace_events'],'trace_complete':r['trace_complete'],'css_rules':r['css_rules'],'css_used_rules':r['css_used_rules'],'js_used':sum(x['covered_units'] for x in cov),'js_total':sum(x['observed_units'] for x in cov),'cpu_top':r['cpu_top'][:5],'physics':r.get('physics')}),flush=True)
        c.close()
    browser.close()
dump('runtime-summary.json',summary)

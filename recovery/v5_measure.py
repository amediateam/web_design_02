import os,sys,json,statistics,subprocess,pathlib,urllib.request,time,hashlib,gzip
from pathlib import Path
mode=sys.argv[1];root=Path(sys.argv[2]).resolve();out=Path(sys.argv[3]).resolve();out.mkdir(parents=True,exist_ok=True)
routes={'physics':['/'],'svg':['/docs','/library'],'docs':['/docs','/library'],'css':['/library']}[mode]
binary=os.environ['LH_BIN'];env=dict(os.environ);env['NEXT_PUBLIC_SITE_URL']='https://recovery.example.invalid';env['NEXT_PUBLIC_SITE_INDEXABLE']='false'
def run(cmd,cwd):subprocess.run(cmd,cwd=cwd,env=env,check=True)
for variant in ['baseline','candidate']:
    work=root/variant
    run(['npm','ci','--no-audit','--no-fund'],work)
    run(['npm','run','build'],work)
    run(['npm','run','typecheck'],work);run(['npm','run','lint'],work)
    run(['npm','run','test:package'],work)
    # Separate E2E status from measurement execution; a failure is still a promotion blocker.
    result=subprocess.run(['npm','run','test:e2e'],cwd=work,env=env)
    print('V5_E2E',json.dumps({'mode':mode,'variant':variant,'exit_code':result.returncode}),flush=True)
    (out/(variant+'-e2e.json')).write_text(json.dumps({'exit_code':result.returncode}))
    files=[p for p in (work/'.next/static').rglob('*') if p.is_file() and p.suffix in ['.js','.css']]
    print('V5_BUNDLE',json.dumps({'mode':mode,'variant':variant,'js_count':sum(p.suffix=='.js' for p in files),'js_bytes':sum(p.stat().st_size for p in files if p.suffix=='.js'),'css_bytes':sum(p.stat().st_size for p in files if p.suffix=='.css'),'js_gzip':sum(len(gzip.compress(p.read_bytes(),mtime=0)) for p in files if p.suffix=='.js')}),flush=True)
servers=[];samples=[]
try:
    for variant,port in [('baseline',3000),('candidate',3001)]:
        log=(out/(variant+'-server.log')).open('w')
        proc=subprocess.Popen(['node','node_modules/next/dist/bin/next','start','--hostname','127.0.0.1','--port',str(port)],cwd=root/variant,env=env,stdout=log,stderr=subprocess.STDOUT);servers.append((proc,log))
        for i in range(45):
            try:
                with urllib.request.urlopen(f'http://127.0.0.1:{port}/',timeout=3) as r:assert r.status==200
                break
            except Exception:time.sleep(1)
        else:raise RuntimeError('server not ready')
    # Same runner and browser executable, alternating order to reduce systematic warmup bias.
    for route in routes:
        label=route.strip('/') or 'home'
        for i in range(1,4):
            order=[('baseline',3000),('candidate',3001)] if i%2 else [('candidate',3001),('baseline',3000)]
            for variant,port in order:
                dest=out/f'{label}-{variant}-{i}.json'
                run([binary,f'http://127.0.0.1:{port}{route}','--chrome-flags=--headless --no-sandbox --disable-dev-shm-usage --host-resolver-rules="MAP api.github.com ~NOTFOUND"','--only-categories=performance,accessibility,best-practices,seo','--output=json',f'--output-path={dest}','--quiet'],root/variant)
                d=json.loads(dest.read_text());a=d['audits'];assert not d.get('runtimeError'),d.get('runtimeError')
                rec={'mode':mode,'route':route,'variant':variant,'sample':i,'lcp':a['largest-contentful-paint']['numericValue'],'tbt':a['total-blocking-time']['numericValue'],'cls':a['cumulative-layout-shift']['numericValue'],'fcp':a['first-contentful-paint']['numericValue'],'performance':100*d['categories']['performance']['score'],'accessibility':100*d['categories']['accessibility']['score']}
                samples.append(rec);print('V5_SAMPLE',json.dumps(rec),flush=True)
    med=[]
    for route in routes:
        by={}
        for variant in ['baseline','candidate']:
            v=[s for s in samples if s['route']==route and s['variant']==variant];assert len(v)==3
            by[variant]={k:statistics.median(s[k] for s in v) for k in ['lcp','tbt','cls','fcp','performance','accessibility']}
        b,c=by['baseline'],by['candidate']
        # Predefined acceptance: meaningful improvement in at least one metric with no material regressions.
        gain=(b['lcp']-c['lcp']>=max(100,b['lcp']*.05) or b['tbt']-c['tbt']>=max(30,b['tbt']*.10))
        guard=c['lcp']<=b['lcp']+max(100,b['lcp']*.05) and c['tbt']<=b['tbt']+max(30,b['tbt']*.10) and c['cls']<=max(.1,b['cls']+.02) and c['performance']>=b['performance']-3 and c['accessibility']>=b['accessibility']-1
        e2e={v:json.loads((out/(v+'-e2e.json')).read_text())['exit_code'] for v in ['baseline','candidate']}
        r={'mode':mode,'route':route,'baseline':b,'candidate':c,'gain':gain,'guard':guard,'e2e':e2e,'eligible':gain and guard and all(x==0 for x in e2e.values())}
        med.append(r);print('V5_MEDIAN',json.dumps(r),flush=True)
    (out/'medians.json').write_text(json.dumps({'samples':samples,'medians':med},indent=2))
finally:
    for proc,log in servers:proc.terminate();proc.wait(timeout=15);log.close()

import json,urllib.request,urllib.error,urllib.parse,os,re,hashlib
from pathlib import Path
out=Path('audit-output');out.mkdir(exist_ok=True)
local='http://127.0.0.1:3000'
def request(path,method='GET',data=None,headers={}):
    try:
        with urllib.request.urlopen(urllib.request.Request(local+path,method=method,data=data,headers=headers),timeout=10) as r:return r.status,dict(r.headers),r.read(3000000)
    except urllib.error.HTTPError as e:return e.code,dict(e.headers),e.read(50000)
cases=[('checkout_no_credentials','/api/sponsor-checkout','POST',b'',503),('webhook_no_credentials','/api/dodo-webhook','POST',b'{}',503),('invalid_logo_name','/api/sponsor-logo/invalid.svg','GET',None,404),('unknown_pack','/library/not-a-pack','GET',None,404),('unknown_checkout','/sponsor/checkout/not-a-placement','GET',None,404),('invalid_season','/api/avatar?season=invalid','GET',None,400)]
results=[]
for name,path,m,d,expected in cases:
    status,h,b=request(path,m,d,{'Content-Type':'application/json'} if d else {})
    results.append({'name':name,'status':status,'expected':expected,'pass':status==expected})
status,h,b=request('/api/avatar?title='+urllib.parse.quote('<qa-test>&"')+'&motion=off')
headers={k.lower():v for k,v in h.items()}
results.append({'name':'svg_csp_nosniff','pass':status==200 and 'sandbox'in headers.get('content-security-policy','') and headers.get('x-content-type-options')=='nosniff','headers':{k:headers.get(k) for k in ['content-security-policy','x-content-type-options','access-control-allow-origin']}})
results.append({'name':'svg_title_escaped','pass':b'<qa-test>' not in b and b'&lt;qa-test&gt;' in b})
page_headers=[]
for path in ['/','/docs','/library','/sponsor']:
    status,h,b=request(path);h={k.lower():v for k,v in h.items()}
    page_headers.append({'path':path,'status':status,'headers':{k:h.get(k) for k in ['content-security-policy','x-frame-options','x-content-type-options','referrer-policy','permissions-policy','strict-transport-security','x-powered-by']}})
# Match original upstream tree without emitting source or potential secret values.
import subprocess
manifest=Path('recovery/upstream-tree.txt').read_text().splitlines(); mismatches=[]
for line in manifest:
    meta,p=line.split('\t',1);expected=meta.split()[2]
    target='recovery/upstream-github/'+p[8:] if p.startswith('.github/') else p
    actual=subprocess.check_output(['git','hash-object','--no-filters',target],text=True).strip()
    if actual!=expected:mismatches.append(p)
summary={'cases':len(results),'passed':sum(r['pass'] for r in results),'original_blobs':len(manifest),'original_matches':len(manifest)-len(mismatches)}
(out/'security.json').write_text(json.dumps({'summary':summary,'checks':results,'page_headers':page_headers,'mismatches':mismatches},indent=2))
print('SECURITY_SUMMARY',json.dumps(summary),flush=True)
for r in results:print('SECURITY_CASE',json.dumps(r),flush=True)
print('PAGE_HEADERS',json.dumps(page_headers),flush=True)
if summary['passed']!=len(results) or mismatches:raise SystemExit(1)

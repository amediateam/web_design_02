import json,hashlib,subprocess,os,urllib.request,urllib.error,urllib.parse
from pathlib import Path
out=Path('audit-output');out.mkdir(exist_ok=True)
base='http://127.0.0.1:3000'
def req(p,method='GET',data=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(base+p,method=method,data=data),timeout=12) as r:return r.status,dict(r.headers),r.read(5000000)
    except urllib.error.HTTPError as e:return e.code,dict(e.headers),e.read(50000)
def check(name,passed,detail=None):
    rows.append(dict(name=name,passed=bool(passed),detail=detail));print('V4_CHECK',json.dumps(rows[-1]),flush=True)
rows=[]
for p in ['/','/docs','/library','/sponsor']:
    status,h,b=req(p);h={k.lower():v for k,v in h.items()}
    check('headers '+p,status==200 and all(h.get(k) for k in ['content-security-policy','x-frame-options','x-content-type-options','referrer-policy','permissions-policy','strict-transport-security']) and "'unsafe-eval'" not in h['content-security-policy'] and "frame-ancestors 'none'" in h['content-security-policy'])
    check('upstream analytics absent '+p,b'talvess.app/script.js' not in b and b'258505f0-8128-4b3f-b26c-6bb30aeeace0' not in b)
    check('canonical independent '+p,('https://recovery.example.invalid'+p).encode() in b)
for p in ['/api/sponsor-checkout','/api/dodo-webhook']:
    status,_,_=req(p,'POST',b'{}');check('no credential '+p,status==503,status)
status,h,b=req('/api/avatar?title='+urllib.parse.quote('<qa-test>&"')+'&motion=off');h={k.lower():v for k,v in h.items()}
check('SVG CSP',status==200 and 'sandbox'in h.get('content-security-policy','') and h.get('x-content-type-options')=='nosniff')
check('SVG escape',b'&lt;qa-test&gt;'in b and b'<qa-test>'not in b)
for p in ['/library/not-a-pack','/sponsor/checkout/not-a-placement','/api/sponsor-logo/invalid.svg']:
    status,_,_=req(p);check('invalid route '+p,status==404,status)
for p in ['/robots.txt','/sitemap.xml']:
    status,_,b=req(p);check('independent noindex '+p,status==200 and (b'Disallow: /'in b if p.endswith('txt') else b'<url>'not in b))
# compare exact public art against retained source; no new production calls.
catalog=json.loads(Path('packages/avatars/catalog.json').read_text())
n=0
for a in catalog:
    for field,edition in [('src','animated'),('still','still')]:
        p=a[field];status,_,b=req(p);raw=(Path('packages/avatars/assets')/a['pack']/edition/(a['slug']+'.svg')).read_bytes()
        n+=int(status==200 and b==raw)
check('all local art exact',n==236,n)
# Verify the original baseline tree without comparing intentionally changed V4 paths.
mismatches=[]
for row in Path('recovery/upstream-tree.txt').read_text().splitlines():
    meta,p=row.split('\t',1);target='recovery/upstream-github/'+p[8:] if p.startswith('.github/') else p
    sha=subprocess.check_output(['git','rev-parse','d9682b8013df6d940f1331424f067d33f25a30b6:'+target],text=True).strip()
    if sha!=meta.split()[2]:mismatches.append(p)
check('baseline 400 blobs',not mismatches,mismatches)
summary={'cases':len(rows),'pass':sum(x['passed'] for x in rows)}
(out/'security-v4.json').write_text(json.dumps({'summary':summary,'checks':rows},indent=2));print('V4_SECURITY_SUMMARY',json.dumps(summary),flush=True)
if summary['pass']!=len(rows):raise SystemExit(1)

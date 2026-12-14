import json,hashlib,urllib.request,urllib.error,urllib.parse,xml.etree.ElementTree as ET,struct,zipfile,io,os,re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
out=Path('audit-output');out.mkdir(exist_ok=True)
local='http://127.0.0.1:3000';remote='https://winkfold.akoder.xyz'
catalog=json.loads(Path('packages/avatars/catalog.json').read_text())
def fetch(base,path,headers={},method='GET',data=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(base+path,headers={'User-Agent':'Winkfold-recovery-audit/3.0',**headers},method=method,data=data),timeout=20) as r:return r.status,r.headers,r.read(8_000_000)
    except urllib.error.HTTPError as e:return e.code,e.headers,e.read(50000)
    except Exception as e:return 0,{},str(e).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def svg(b):
    try:
        root=ET.fromstring(b);return root.tag.endswith('}svg') or root.tag=='svg'
    except Exception:return False
def asset(x):
    rows=[]
    for field,edition in [('src','animated'),('still','still')]:
        path=x[field];source=Path('packages/avatars/assets')/x['pack']/edition/(x['slug']+'.svg')
        a,ah,ab=fetch(remote,path);b,bh,bb=fetch(local,path)
        raw=source.read_bytes()
        rows.append(dict(id=x['id'],edition=edition,path=path,source_sha=sha(raw),source_xml=svg(raw),production_status=a,local_status=b,production_xml=svg(ab),local_xml=svg(bb),exact=sha(ab)==sha(bb),source_matches_local=sha(raw)==sha(bb),production_sha=sha(ab),local_sha=sha(bb)))
    return rows
def avatar(x):
    path='/api/avatar?'+urllib.parse.urlencode({'avatar':x['id'],'size':64,'format':'png','season':'winter'})
    a,ah,ab=fetch(remote,path);b,bh,bb=fetch(local,path)
    def size(z):return list(struct.unpack('>II',z[16:24])) if z[:8]==b'\x89PNG\r\n\x1a\n' else None
    return dict(id=x['id'],status=[a,b],sizes=[size(ab),size(bb)],exact=sha(ab)==sha(bb))
with ThreadPoolExecutor(max_workers=3) as ex: assets=[r for batch in ex.map(asset,catalog) for r in batch]
with ThreadPoolExecutor(max_workers=3) as ex: avatars=list(ex.map(avatar,catalog))
summary={'catalog':len(catalog),'unique_ids':len({x['id'] for x in catalog}),'source_svg_valid':sum(x['source_xml'] for x in assets),'svg_cases':len(assets),'svg_both_valid':sum(x['production_status']==x['local_status']==200 and x['production_xml'] and x['local_xml'] for x in assets),'svg_exact':sum(x['exact'] and x['production_status']==x['local_status']==200 for x in assets),'png_cases':len(avatars),'png_valid':sum(x['status']==[200,200] and x['sizes']==[[64,64],[64,64]] for x in avatars),'png_exact':sum(x['exact'] and x['status']==[200,200] for x in avatars)}
(out/'avatar-audit.json').write_text(json.dumps({'summary':summary,'assets':assets,'avatars':avatars},indent=2))
print('AVATAR_SUMMARY',json.dumps(summary),flush=True)
for r in assets:
    if not r['exact'] or not r['local_xml'] or not r['production_xml']:print('ASSET_DIFF',json.dumps(r),flush=True)
for r in avatars:
    if not r['exact'] or r['sizes']!=[[64,64],[64,64]]:print('PNG_DIFF',json.dumps(r),flush=True)
# targeted API cases beyond V2
cases=[]
for shape in ['circle','squircle','square','auto']:
    for season in ['spring','summer','autumn','winter']:
        cases.append(('/api/avatar?'+urllib.parse.urlencode({'avatar':'profiles/combed-side-part','shape':shape,'season':season,'size':96,'motion':'off','palette':'tonal'}),200))
for pack in ['doodles','blocks','profiles','bloom','stamps','pixels']:
    cases.append(('/api/avatars/zip?'+urllib.parse.urlencode({'pack':pack,'shape':'circle','size':96,'season':'summer'}),200))
for size in ['1','999','not-a-number']:
    cases.append(('/api/avatar?format=png&size='+size,200))
cases.extend([('/api/avatar?season=invalid',400),('/api/avatars/zip?season=invalid',400),('/api/avatar?title='+urllib.parse.quote('QA < & " >')+'&motion=off',200),('/api/avatar?download=1&avatar=blocks/bright-eyed',200),('/api/avatar?season=auto',200)])
api=[]
for path,expected in cases:
    row={'path':path,'expected':expected,'sides':{}}
    for side,base in [('production',remote),('local',local)]:
        status,h,b=fetch(base,path);typ=h.get('Content-Type','');r={'status':status,'type':typ,'sha':sha(b),'etag':h.get('ETag'),'cache':h.get('Cache-Control'),'disposition':h.get('Content-Disposition')}
        if 'svg' in typ:r['valid']=svg(b)
        if 'png' in typ:r['valid']=b[:8]==b'\x89PNG\r\n\x1a\n';r['dimensions']=list(struct.unpack('>II',b[16:24])) if r['valid'] else None
        if 'zip' in typ:
            try:
                with zipfile.ZipFile(io.BytesIO(b)) as z:r['valid']=z.testzip() is None and all(svg(z.read(n)) for n in z.namelist());r['entries']=len(z.namelist())
            except Exception:r['valid']=False
        if r['etag'] and status==200:r['conditional']=fetch(base,path,{'If-None-Match':r['etag']})[0]
        row['sides'][side]=r
    a,b=row['sides'].values();row['exact']=a['sha']==b['sha'];row['contract_ok']=a['status']==b['status']==expected and a['type'].split(';')[0]==b['type'].split(';')[0] and a.get('valid',True) and b.get('valid',True);api.append(row)
    print('EXT_API',json.dumps(row),flush=True)
s={'cases':len(api),'contract_ok':sum(x['contract_ok'] for x in api),'exact':sum(x['exact'] for x in api),'conditional_pairs':sum(all(y.get('conditional')==304 for y in x['sides'].values()) for x in api)}
(out/'extended-api.json').write_text(json.dumps({'summary':s,'cases':api},indent=2));print('EXT_API_SUMMARY',json.dumps(s),flush=True)
if summary['svg_both_valid']!=236 or summary['png_valid']!=118 or s['contract_ok']!=len(api):raise SystemExit(1)

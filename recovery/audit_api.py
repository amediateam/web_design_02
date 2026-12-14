import urllib.request,urllib.error,hashlib,json,io,zipfile,struct
from pathlib import Path
from xml.etree import ElementTree as ET
bases={'production':'https://winkfold.akoder.xyz','local':'http://127.0.0.1:3000'}
paths=['/api/avatars','/api/avatar?name=RecoveryAudit&pack=profiles&season=winter&size=64&motion=off','/api/avatar?name=RecoveryAudit&pack=profiles&season=winter&size=64&format=png','/api/avatar?season=invalid','/api/avatars/zip?pack=bloom&season=winter&size=128','/api/avatars/zip?season=invalid','/library/avatar-styles.css','/robots.txt','/sitemap.xml','/manifest.webmanifest','/llms.txt','/llms-full.txt','/winkfold-logo.svg','/snow-left.webp','/snow-right.webp','/sounds/copy-confirm.mp3','/sounds/ice-crack.mp3']
def fetch(url,headers={}):
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Winkfold-recovery-audit/2.0',**headers}),timeout=20) as r:return r.status,r.headers,r.read(5_000_000)
    except urllib.error.HTTPError as e:return e.code,e.headers,e.read(50000)
    except Exception as e:return 0,{},str(e).encode()
def inspect(base,path):
    status,h,b=fetch(base+path); typ=h.get('Content-Type','');r={'status':status,'type':typ,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'etag':h.get('ETag'),'cache':h.get('Cache-Control')}
    try:
        if 'image/svg+xml' in typ:r['svg_root']=ET.fromstring(b).tag
        if 'image/png' in typ:r['png_size']=struct.unpack('>II',b[16:24]) if b[:8]==b'\x89PNG\r\n\x1a\n' else None
        if 'application/zip' in typ:
            with zipfile.ZipFile(io.BytesIO(b)) as z:r['zip_entries']=sorted(z.namelist());r['zip_crc_ok']=z.testzip() is None
        if 'json' in typ:r['json_type']=type(json.loads(b)).__name__
        if r['etag'] and path.startswith('/api/avatar') and status==200:r['conditional_status']=fetch(base+path,{'If-None-Match':r['etag']})[0]
    except Exception as e:r['parse_error']=str(e)
    return r
rows=[]
for path in paths:
    a=inspect(bases['production'],path);b=inspect(bases['local'],path)
    row={'path':path,'production':a,'local':b,'byte_match':a['sha256']==b['sha256'],'status_match':a['status']==b['status'],'type_match':a['type'].split(';')[0]==b['type'].split(';')[0]}
    rows.append(row); print('API_CASE',json.dumps({'path':path,'status':[a['status'],b['status']],'bytes_equal':row['byte_match'],'type_equal':row['type_match'],'conditional':[a.get('conditional_status'),b.get('conditional_status')],'png':[a.get('png_size'),b.get('png_size')],'zip':[len(a.get('zip_entries',[])),len(b.get('zip_entries',[]))],'parse_errors':[a.get('parse_error'),b.get('parse_error')]}),flush=True)
summary={'cases':len(rows),'status_matches':sum(x['status_match'] for x in rows),'type_matches':sum(x['type_match'] for x in rows),'byte_matches':sum(x['byte_match'] for x in rows),'parse_errors':sum('parse_error'in x[s] for x in rows for s in ('production','local'))}
Path('audit-output').mkdir(exist_ok=True);Path('audit-output/api.json').write_text(json.dumps({'summary':summary,'cases':rows},indent=2))
print('API_SUMMARY',json.dumps(summary),flush=True)
if summary['status_matches']!=len(rows) or summary['parse_errors']:raise SystemExit(1)

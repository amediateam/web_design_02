import hashlib,json,re,os,urllib.request,urllib.error
from urllib.parse import urljoin,urlsplit
from pathlib import Path
from collections import deque
base='https://winkfold.akoder.xyz'
paths=['/','/docs','/docs/boring-avatars-alternative','/library','/library/doodles','/library/blocks','/library/profiles','/library/bloom','/library/stamps','/library/pixels','/sponsor']
out=Path(os.environ.get('AUDIT_OUT','audit-output'));out.mkdir(exist_ok=True)
def fetch(url,headers={}):
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Winkfold-recovery-audit/2.0',**headers}),timeout=15) as r:
            return r.status,dict(r.headers),r.read(5_000_000)
    except urllib.error.HTTPError as e:return e.code,dict(e.headers),e.read(50000)
    except Exception as e:return 0,{},str(e).encode()
def digest(b):return hashlib.sha256(b).hexdigest()
def localfiles(root):
    return [(str(p.relative_to(root)),p.read_bytes()) for p in root.rglob('*') if p.is_file() and p.suffix in ('.js','.css')]
local=localfiles(Path('.next/static'))
byhash={}
for p,b in local:byhash.setdefault(digest(b),[]).append(p)
q=deque(base+p for p in paths);seen=set();records=[]
pat=re.compile(r'(?:(?:/_next/)?static/(?:immutable/)?chunks/|(?:\./)?chunks/)[A-Za-z0-9_.~/-]+\.(?:js|css)(?![A-Za-z0-9.])')
# Candidate token normalization is explicitly heuristic, never exact equivalence.
def norm(s):
    s=re.sub(r'(?:/_next/)?static/(?:immutable/)?chunks/[A-Za-z0-9_.~-]+\.(js|css)',r'CHUNK.\1',s)
    s=re.sub(r'(?<=chunks/)[A-Za-z0-9_.~-]+\.(js|css)',r'CHUNK.\1',s)
    return s
def shingles(s):
    t=re.findall(r'[A-Za-z_$][\w$]*|\d+|[^\s]',norm(s))
    return set(zip(t,t[1:],t[2:],t[3:]))
# Compare seven nonidentical chunks using token shingles plus length; report only top candidates.
while q and len(seen)<120:
    u=q.popleft()
    if u in seen:continue
    seen.add(u);status,h,b=fetch(u)
    if status!=200:continue
    s=b.decode('utf8','replace').replace('\\/','/')
    for ref in set(pat.findall(s)):
        if ref.startswith('/_next/'):v=base+ref
        elif ref.startswith('static/'):v=base+'/_next/'+ref
        else:v=base+'/_next/static/immutable/'+ref.lstrip('./')
        if v not in seen:q.append(v)
    if u.endswith(('.js','.css')):
        rec={'url':u,'bytes':len(b),'sha256':digest(b),'exact':byhash.get(digest(b),[])}
        if not rec['exact']:
            a=shingles(s)
            scores=[]
            for p,raw in local:
                if not p.endswith(u.rsplit('.',1)[1]):continue
                if not .35<=len(raw)/max(1,len(b))<=2.8:continue
                z=shingles(raw.decode('utf8','replace'));score=len(a&z)/max(1,len(a|z))
                scores.append((round(score,5),p,len(raw)))
            rec['heuristic_candidates']=sorted(scores,reverse=True)[:3]
        records.append(rec)
summary={'commit':os.environ.get('CANDIDATE','baseline'),'chunks':len(records),'exact':sum(bool(x['exact']) for x in records),'unmatched':sum(not x['exact'] for x in records),'crawl_seen':len(seen),'queue_remaining':len(q)}
(out/'chunks.json').write_text(json.dumps({'summary':summary,'chunks':records},indent=2))
print('CHUNK_SUMMARY',json.dumps(summary),flush=True)
for x in records:
    if not x['exact']:print('UNMATCHED',json.dumps(x),flush=True)

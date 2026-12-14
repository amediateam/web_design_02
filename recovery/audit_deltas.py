import json,re,hashlib,os,subprocess,tempfile,urllib.request
from pathlib import Path
base='https://winkfold.akoder.xyz'
pairs={
'2z41im90ycgqq.css':'04m7e19ljtnbf.css',
'2cmxolmq9hcw4.js':'32s0bj4dsz7vn.js',
'08amms5idqzb3.js':'0i_ds6ak-alh-.js',
'2qp62hdx_a0rs.js':'0foi0yewhxk9-.js',
'25z0-i_t7_r_h.css':'017htcpr2ktik.css',
'11y4q1tl7urwx.js':'06u3fo34cc4ga.js',
'2_jx6edn_gs3q.js':'3894-7txlclxv.js'}
out=Path(os.environ['AUDIT_OUT']);out.mkdir(exist_ok=True)
def get(path):
    with urllib.request.urlopen(urllib.request.Request(base+path,headers={'User-Agent':'Winkfold-recovery-audit/2.0'}),timeout=20) as r:
        return r.read(5_000_000),dict(r.headers)
def toks(s):
    return re.findall(r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[A-Za-z_$][\w$]*|\d+|\s+|[^\s]''',s)
def sh(s):
    t=toks(s);return set(zip(t,t[1:],t[2:],t[3:]))
def chunknorm(s):
    return re.sub(r'(?:/_next/)?static/(?:immutable/)?chunks/[A-Za-z0-9_.~-]+\.(js|css)',r'CHUNK.\1',s)
def token_diff(a,b):
    with tempfile.TemporaryDirectory() as d:
        x=Path(d)/'production';y=Path(d)/'local'
        x.write_text('\n'.join(json.dumps(t,ensure_ascii=True) for t in toks(a))+'\n')
        y.write_text('\n'.join(json.dumps(t,ensure_ascii=True) for t in toks(b))+'\n')
        r=subprocess.run(['git','diff','--no-index','--histogram','--unified=2','--',str(x),str(y)],capture_output=True,text=True,timeout=45)
        if r.returncode not in (0,1):raise RuntimeError(r.stderr[:500])
        hunks=[];h=None
        for line in r.stdout.splitlines():
            if line.startswith('@@'):
                h={'header':line,'production':[],'local':[],'context':[]};hunks.append(h)
            elif h is not None and line[:1] in ('-','+',' '):
                h[{'-':'production','+':'local',' ':'context'}[line[0]]].append(line[1:])
        return {'hunks':len(hunks),'removed_tokens':sum(len(h['production']) for h in hunks),'added_tokens':sum(len(h['local']) for h in hunks),'details':hunks}
root=Path('.next/static')
local={p.name:p for p in root.rglob('*') if p.is_file() and p.suffix in ('.js','.css')}
manifest=[p for p in Path('.next/server/app').rglob('*client-reference-manifest.js')]
records=[]
for remote,expected in pairs.items():
    data,_=get('/_next/static/immutable/chunks/'+remote);a=data.decode('utf-8','replace')
    if expected not in local:
        aset=sh(a);scores=[]
        for name,p in local.items():
            if p.suffix!=Path(remote).suffix or not .35<=p.stat().st_size/max(1,len(data))<=2.8:continue
            s=sh(p.read_text(errors='replace'));scores.append((len(aset&s)/max(1,len(aset|s)),name))
        if not scores:raise RuntimeError('No local candidate')
        expected=max(scores)[1]
    path=local[expected];b=path.read_text(errors='replace')
    diff=token_diff(a,b)
    routes=[]
    for p in manifest:
        if expected in p.read_text(errors='replace'):routes.append(str(p))
    rec={'remote':remote,'local':str(path),'production_bytes':len(data),'local_bytes':path.stat().st_size,'normalized_chunk_paths_equal':chunknorm(a)==chunknorm(b),'manifest_references':routes,'diff':diff}
    records.append(rec)
    short={k:v for k,v in rec.items() if k!='diff'}
    short.update({k:v for k,v in diff.items() if k!='details'})
    short['examples']=[{'production':h['production'][:10],'local':h['local'][:10]} for h in diff['details'][:5]]
    print('DELTA',json.dumps(short),flush=True)
html,headers=get('/')
safe_headers={k:v for k,v in headers.items() if k.lower() in ('x-vercel-id','x-vercel-cache','x-powered-by','etag','server','last-modified','x-nextjs-cache','x-deployment-id')}
markers=sorted(set(re.findall(r'dpl_[A-Za-z0-9]+',html.decode(errors='replace'))))
(out/'deltas.json').write_text(json.dumps({'records':records,'public_headers':safe_headers,'deployment_id_markers':markers,'scope':'lexical token differences, not AST or semantic equivalence'},indent=2))
print('DEPLOYMENT_MARKERS',json.dumps({'headers':safe_headers,'markers':markers}),flush=True)

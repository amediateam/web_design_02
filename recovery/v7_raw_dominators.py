import json,collections,array,sys
from pathlib import Path
out=Path('audit-output');out.mkdir(exist_ok=True)
# Strong graph only. Weak edges excluded. Compute immediate dominators on reachable graph
# using reverse-postorder iterative intersect; report retained SELF bytes, not browser native memory.
def analyze(p):
    h=json.loads(p.read_text());meta=h['snapshot']['meta'];nf=meta['node_fields'];ef=meta['edge_fields'];n=h['nodes'];e=h['edges'];strings=h['strings'];N=len(n)//len(nf)
    ni={k:i for i,k in enumerate(nf)};ei={k:i for i,k in enumerate(ef)};nt=meta['node_types'][ni['type']];et=meta['edge_types'][ei['type']]
    def get(i,k):return n[i*len(nf)+ni[k]]
    def name(i):return strings[get(i,'name')]
    def typ(i):return nt[get(i,'type')]
    adj=[[] for _ in range(N)];pred=[[] for _ in range(N)];pos=0
    edge_names={}
    for u in range(N):
        for _ in range(get(u,'edge_count')):
            t=et[e[pos+ei['type']]];v=e[pos+ei['to_node']]//len(nf);k=e[pos+ei['name_or_index']];pos+=len(ef)
            if t=='weak':continue
            adj[u].append(v);pred[v].append(u)
            # retain edge labels only for BFS predecessor paths below
    visited=bytearray(N);visited[0]=1;stack=[(0,0)];post=[]
    while stack:
        u,j=stack[-1]
        if j<len(adj[u]):
            v=adj[u][j];stack[-1]=(u,j+1)
            if not visited[v]:visited[v]=1;stack.append((v,0))
        else:post.append(u);stack.pop()
    order=post[::-1];rank=array.array('i',[-1])*N
    for i,u in enumerate(order):rank[u]=i
    dom=array.array('i',[-1])*N;dom[0]=0
    def intersect(a,b):
        while a!=b:
            while rank[a]>rank[b]:a=dom[a]
            while rank[b]>rank[a]:b=dom[b]
        return a
    rounds=0
    while True:
        changed=False;rounds+=1
        for u in order[1:]:
            ps=[v for v in pred[u] if dom[v]>=0]
            if not ps:continue
            d=ps[0]
            for v in ps[1:]:d=intersect(v,d)
            if dom[u]!=d:dom[u]=d;changed=True
        if not changed:break
        if rounds>=100:raise RuntimeError('dominator convergence cap')
    retained=array.array('Q',(get(i,'self_size') for i in range(N)))
    for u in reversed(order[1:]):retained[dom[u]]+=retained[u]
    # One shortest strong retaining path from root. Edge labels resolved from source adjacency.
    parent=array.array('i',[-1])*N;parent[0]=0;q=collections.deque([0])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if parent[v]<0:parent[v]=u;q.append(v)
    def path(i):
        a=[]
        while i!=0 and len(a)<35:
            a.append({'node':name(i),'type':typ(i),'id':get(i,'id')});i=parent[i]
            if i<0:break
        return a[::-1]
    groups=collections.defaultdict(lambda:[0,0])
    for i in order:
        key=(typ(i),name(i));groups[key][0]+=1;groups[key][1]+=get(i,'self_size')
    top=[{'name':k[1],'type':k[0],'count':v[0],'self_bytes':v[1]} for k,v in sorted(groups.items(),key=lambda x:-x[1][1])[:30]]
    targets=[i for i in order if ('detached' in name(i).lower() or (typ(i) in ('native','object') and any(x in name(i) for x in ['HTMLDocument','HTMLDivElement','EventListener','SVGDocument','Window'])))]
    selected=sorted(targets,key=lambda i:-retained[i])[:15]
    detached=[i for i in order if 'detachedness' in ni and get(i,'detachedness')==2]
    r={'file':p.name,'nodes':N,'reachable':len(order),'rounds':rounds,'strong_edges':sum(map(len,adj)),'top_groups':top,'detached_nodes':len(detached),'targets_count':len(targets),'retaining_paths':[{'name':name(i),'type':typ(i),'id':get(i,'id'),'self_bytes':get(i,'self_size'),'retained_self_bytes':retained[i],'immediate_dominator':name(dom[i]),'root_path':path(i)} for i in selected]}
    dc=collections.Counter((typ(i),name(i)) for i in detached)
    r['detached_groups']=[{'type':k[0],'name':k[1],'count':v} for k,v in dc.most_common(20)]
    reps=[]
    for k,v in dc.most_common(8):
        i=next(x for x in detached if (typ(x),name(x))==k)
        chain=[];u=i
        while u!=0 and len(chain)<35:
            par=parent[u];chain.append({'name':name(u),'type':typ(u),'dominator':name(dom[u]),'parent':name(par) if par>=0 else None})
            if par<0:break
            u=par
        reps.append({'count':v,'type':k[0],'name':k[1],'retained_self_bytes':retained[i],'path':chain[::-1]})
    r['detached_paths']=reps
    print('V7_DETACHED',json.dumps({'file':p.name,'groups':r['detached_groups'],'paths':reps[:4]}),flush=True)
    return r
results=[]
for p in sorted(Path('heaps').rglob('*.heapsnapshot')):
    r=analyze(p);results.append(r)
    print('V7_DOMINATORS',json.dumps({k:v for k,v in r.items() if k!='retaining_paths' and k!='top_groups'}),flush=True)
    print('V7_RETAINERS',json.dumps({'file':p.name,'top':r['retaining_paths'][:3]}),flush=True)
(out/'dominators.json').write_text(json.dumps(results,indent=2))
if len(results)!=6:raise SystemExit('Expected six handle-free control snapshots')

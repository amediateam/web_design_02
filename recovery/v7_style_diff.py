import json,collections
from pathlib import Path
out=Path('audit-output');out.mkdir(exist_ok=True)
rows=[]
for p in sorted(Path('states').rglob('pack-state.json')):
    for r in json.loads(p.read_text()):
        a,b=r['details'];counts=collections.Counter();examples=[]
        for x,y in zip(a['state'],b['state']):
            if len(x['styles'])!=len(y['styles']):counts['node-count']+=1
            for i,(u,v) in enumerate(zip(x['styles'],y['styles'])):
                for j,k in enumerate(['tag','animationName','animationDuration','animationTimingFunction','fill','stroke','opacity']):
                    if u[j]!=v[j]:
                        counts[k]+=1
                        if len(examples)<12:examples.append({'id':x['id'],'index':i,'property':k,'base':u[j],'candidate':v[j]})
        x={'engine':r['engine'],'pack':r['pack'],'counts':dict(counts),'examples':examples}
        rows.append(x);print('V7_STYLE_DIFF',json.dumps(x),flush=True)
(out/'style-diffs.json').write_text(json.dumps(rows,indent=2))
if len(rows)!=18:raise SystemExit(1)

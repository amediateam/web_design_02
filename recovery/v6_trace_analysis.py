import json,collections
from pathlib import Path
root=Path('profiles');out=Path('audit-output');out.mkdir(exist_ok=True)
def merged_ms(ranges):
    total=0;end=0
    for a,b in sorted(ranges):
        if b>end:total+=b-max(a,end);end=b
    return total/1000
results=[]
for p in root.rglob('*-trace.json'):
    route=p.name.removesuffix('-trace.json');events=json.loads(p.read_text())['traceEvents']
    threads={(x.get('pid'),x.get('tid')):x.get('args',{}).get('name') for x in events if x.get('name')=='thread_name'}
    main=[k for k,v in threads.items() if v=='CrRendererMain']
    groups=collections.defaultdict(list)
    for x in events:
        if x.get('ph')=='X' and (x.get('pid'),x.get('tid')) in main and x.get('dur',0)>0:groups[x['name']].append((x['ts'],x['ts']+x['dur']))
    totals={k:round(merged_ms(v),3) for k,v in groups.items()}
    r={'route':route,'renderer_main_threads':len(main),'union_ms_by_event':dict(sorted(totals.items(),key=lambda x:-x[1])[:25]),'main_run_tasks':len(groups.get('RunTask',[]))}
    results.append(r);print('V6_TRACE_ANALYSIS',json.dumps(r),flush=True)
(out/'main-thread-analysis.json').write_text(json.dumps(results,indent=2))
if len(results)!=3 or any(not r['renderer_main_threads'] for r in results):raise SystemExit('Missing renderer main-thread trace metadata')

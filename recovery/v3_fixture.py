import json,os,subprocess,urllib.request,urllib.error,re
from pathlib import Path
out=Path('audit-output');out.mkdir(exist_ok=True)
base='http://127.0.0.1:3000'
def get(p):
    with urllib.request.urlopen(base+p,timeout=15) as r:return r.status,r.read().decode('utf8','replace')
mode=os.environ['FIXTURE_MODE'];rows=[]
for path in ['/','/docs','/library','/sponsor','/sponsor/checkout/title','/sponsor/checkout/doodles']:
    status,html=get(path)
    row={'path':path,'status':status,'synthetic_title_visible':'Recovery QA Synthetic Sponsor' in html,'booked_text':'This sponsor spot is already booked.' in html,'form_present':'Company details' in html}
    if path=='/sponsor/checkout/title':row['expected']=row['booked_text'] if mode=='booked' else row['form_present'] and not row['booked_text']
    elif path=='/sponsor/checkout/doodles':row['expected']=row['form_present'] and not row['booked_text']
    else:row['expected']=row['synthetic_title_visible'] if mode=='booked' else not row['synthetic_title_visible']
    rows.append(row);print('FIXTURE_CASE',json.dumps(row),flush=True)
summary={'mode':mode,'cases':len(rows),'passed':sum(x['status']==200 and x['expected'] for x in rows)}
(out/(mode+'.json')).write_text(json.dumps({'summary':summary,'rows':rows},indent=2));print('FIXTURE_SUMMARY',json.dumps(summary),flush=True)
if summary['passed']!=len(rows):raise SystemExit(1)

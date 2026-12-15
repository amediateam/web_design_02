import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
engine=os.environ['ENGINE'];rows=[]
packs=['doodles','blocks','profiles','bloom','stamps','pixels']
with sync_playwright() as p:
    b=getattr(p,engine).launch()
    for pack in packs:
        results=[]
        for side,port in [('base',3000),('candidate',3001)]:
            c=b.new_context(viewport={'width':1440,'height':900},reduced_motion='no-preference')
            c.route('https://**/*',lambda r:r.abort());page=c.new_page()
            r=page.goto(f'http://127.0.0.1:{port}/library/{pack}',wait_until='load')
            page.wait_for_timeout(500)
            avatars=page.locator('svg[data-wf-id]')
            ids=avatars.evaluate_all("(xs)=>xs.map(x=>x.dataset.wfId)")
            state=[]
            for i in range(avatars.count()):
                a=avatars.nth(i);a.scroll_into_view_if_needed();a.hover()
                # Sample animation and computed style declarations, not evolving transforms.
                rec=a.evaluate("""e=>({id:e.dataset.wfId,styles:[e,...e.querySelectorAll('*')].map(x=>{let s=getComputedStyle(x);return [x.tagName,s.animationName,s.animationDuration,s.animationTimingFunction,s.fill,s.stroke,s.opacity]})})""")
                state.append(rec)
            results.append({'side':side,'status':r.status,'ids':ids,'state':state,'inline_style_chars':page.evaluate("[...document.querySelectorAll('style')].reduce((n,e)=>n+e.textContent.length,0)")})
            c.close()
        a,bx=results
        rec={'engine':engine,'pack':pack,'count':len(a['ids']),'ids_equal':a['ids']==bx['ids'],'style_equal':a['state']==bx['state'],'status':[a['status'],bx['status']],'inline_chars':[a['inline_style_chars'],bx['inline_style_chars']],'details':results}
        rows.append(rec);print('V7_PACK_STATE',json.dumps({k:v for k,v in rec.items() if k!='details'}),flush=True)
    b.close()
(out/'pack-state.json').write_text(json.dumps(rows,indent=2))
if not all(r['count']>0 and r['ids_equal'] and r['style_equal'] and r['status']==[200,200] for r in rows):raise SystemExit(1)

import json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
catalog=json.loads(Path('packages/avatars/catalog.json').read_text())
paths=[{'id':a['id'],'edition':edition,'url':a[field]} for a in catalog for field,edition in [('src','animated'),('still','still')]]
assert len(paths)==236
rows=[];controls=[]
with sync_playwright() as p:
    for eng in ['firefox','chromium','webkit']:
        b=getattr(p,eng).launch();page=b.new_page()
        page.route('https://**/*',lambda r:r.abort());page.goto('http://127.0.0.1:3000/robots.txt')
        for i in range(0,len(paths),12):
            batch=page.evaluate("""async items=>Promise.all(items.map(async a=>{const img=new Image();img.src=a.url;let ok=false,error=null;try{await Promise.race([img.decode(),new Promise((_,reject)=>setTimeout(()=>reject(Error('timeout')),5000))]);ok=true}catch(e){error=String(e)}let visiblePixels=null,drawError=null;if(ok&&a.edition==='still'){try{const c=document.createElement('canvas');c.width=c.height=64;const ctx=c.getContext('2d');ctx.drawImage(img,0,0,64,64);const d=ctx.getImageData(0,0,64,64).data;visiblePixels=0;for(let j=3;j<d.length;j+=4)if(d[j])visiblePixels++}catch(e){drawError=String(e)}}return {...a,ok,error,visiblePixels,drawError,w:img.naturalWidth,h:img.naturalHeight}}))""",paths[i:i+12])
            for r in batch:r['engine']=eng;rows.append(r)
        neg=page.evaluate("""async()=>{let urls=['/art/does-not-exist.svg',URL.createObjectURL(new Blob(['<svg broken'],{type:'image/svg+xml'}))];return Promise.all(urls.map(async url=>{let i=new Image();i.src=url;try{await i.decode();return false}catch{return true}}))}""")
        controls.append({'engine':eng,'invalid_rejected':neg})
        subset=[r for r in rows if r['engine']==eng]
        print('V6_CATALOG_DECODE',json.dumps({'engine':eng,'cases':len(subset),'decoded':sum(r['ok'] for r in subset),'zero_intrinsic':sum(r['w']==0 for r in subset),'still_drawn':sum(r['edition']=='still' and (r['visiblePixels'] or 0)>0 for r in subset),'negative_controls':neg,'failures':[r for r in subset if not r['ok'] or (r['edition']=='still' and not r['visiblePixels'])]}),flush=True)
        b.close()
(out/'catalog-decode.json').write_text(json.dumps({'rows':rows,'negative_controls':controls},indent=2))
if len(rows)!=708 or any(not r['ok'] or (r['edition']=='still' and not r['visiblePixels']) for r in rows) or not all(all(c['invalid_rejected']) for c in controls):raise SystemExit(1)

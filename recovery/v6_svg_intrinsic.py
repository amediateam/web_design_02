import json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 80"><rect width="100" height="80" fill="red"/></svg>'
with sync_playwright() as p:
    results=[]
    for eng in ['firefox','chromium','webkit']:
        b=getattr(p,eng).launch()
        page=b.new_page();page.goto('http://127.0.0.1:3000/')
        for name,body in [('viewbox',svg),('dimensions',svg.replace('viewBox=', 'width="100" height="80" viewBox='))]:
            r=page.evaluate("""async (body)=>{const url=URL.createObjectURL(new Blob([body],{type:'image/svg+xml'}));const i=new Image();i.width=100;i.height=80;document.body.append(i);i.src=url;let decoded=true,error=null;try{await i.decode()}catch(e){decoded=false;error=String(e)}const c=document.createElement('canvas');c.width=100;c.height=80;const ctx=c.getContext('2d');let pixel=null,drawError=null;try{ctx.drawImage(i,0,0,100,80);pixel=[...ctx.getImageData(50,40,1,1).data]}catch(e){drawError=String(e)}const r={decoded,error,naturalWidth:i.naturalWidth,naturalHeight:i.naturalHeight,renderedWidth:i.getBoundingClientRect().width,renderedHeight:i.getBoundingClientRect().height,pixel,drawError};i.remove();URL.revokeObjectURL(url);return r}""",body)
            r.update(engine=eng,fixture=name);results.append(r);print('V6_INTRINSIC',json.dumps(r),flush=True)
        b.close()
(out/'intrinsic.json').write_text(json.dumps(results,indent=2))

import json,shutil
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
bases=['https://winkfold.akoder.xyz','http://127.0.0.1:3000']
packs=['doodles','blocks','profiles','bloom','stamps','pixels']
paths=['/','/docs','/docs/boring-avatars-alternative','/library',*['/library/'+p for p in packs],'/sponsor',*['/sponsor/checkout/'+p for p in ['title',*packs]]]
rows=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('google-chrome') or shutil.which('chromium'))
    for i,path in enumerate(paths):
        rec={'path':path,'sides':[]}
        for side,base in enumerate(bases):
            c=browser.new_context(viewport={'width':390,'height':844},device_scale_factor=1,color_scheme='light',reduced_motion='reduce',service_workers='block')
            c.route('**/*',lambda r,b=base:r.continue_() if r.request.method in ('GET','HEAD') and urlparse(r.request.url).netloc==urlparse(b).netloc else r.abort())
            page=c.new_page();page.set_default_timeout(10000);errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            item={'side':'production' if side==0 else 'v3'}
            try:
                r=page.goto(base+path,wait_until='domcontentloaded',timeout=25000);item['status']=r.status
                page.evaluate("Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,2500))])")
                page.evaluate("""async()=>{const h=Math.min(document.documentElement.scrollHeight,40000);for(let y=0;y<h;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,12))}scrollTo(0,0)}""")
                page.wait_for_timeout(200)
                item.update(page.evaluate("()=>({width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight})"))
                file=out/f'{i:02d}-{side}.png';page.screenshot(path=str(file),full_page=True,animations='disabled',timeout=25000);item['image']=file.name
            except Exception as e:item['error']=str(e)[:600]
            item['page_errors']=errors;rec['sides'].append(item);c.close()
        a,b=rec['sides']
        if a.get('image') and b.get('image'):
            x=Image.open(out/a['image']).convert('RGB');y=Image.open(out/b['image']).convert('RGB');w,h=max(x.width,y.width),max(x.height,y.height)
            aa=Image.new('RGB',(w,h),(255,0,255));bb=aa.copy();aa.paste(x);bb.paste(y)
            d=ImageChops.difference(aa,bb);r,g,bl=d.split();m=ImageChops.lighter(ImageChops.lighter(r,g),bl);hist=m.histogram()
            rec['diff_pct']=round(100*sum(hist[1:])/(w*h),5);rec['diff_gt16_pct']=round(100*sum(hist[17:])/(w*h),5);d.save(out/f'{i:02d}-diff.png')
        rows.append(rec);print('MOBILE_BASELINE_CASE',json.dumps(rec),flush=True)
    browser.close()
summary={'pairs':len(rows),'http200_pairs':sum(all(x.get('status')==200 for x in r['sides']) for r in rows),'full_page_pairs':sum('diff_pct'in r for r in rows),'raw_exact':sum(r.get('diff_pct')==0 for r in rows),'raw_le1pct':sum(r.get('diff_gt16_pct',101)<=1 for r in rows),'errors':sum('error'in x or bool(x['page_errors']) for r in rows for x in r['sides'])}
(out/'v3-mobile-completion.json').write_text(json.dumps({'summary':summary,'pages':rows},indent=2));print('MOBILE_BASELINE_SUMMARY',json.dumps(summary),flush=True)
if summary['http200_pairs']!=18 or summary['full_page_pairs']!=18 or summary['errors']:raise SystemExit(1)

import json,hashlib,re
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
rows=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context()
    c.route('https://**/*',lambda r:r.abort())
    page=c.new_page()
    for pack in ['doodles','blocks','profiles','bloom','stamps','pixels']:
        for side,port in [('baseline',3000),('candidate',3001)]:
            base=f'http://127.0.0.1:{port}'
            page.goto(base+'/library/'+pack,wait_until='load')
            hrefs=page.evaluate("()=>[...document.querySelectorAll('link[rel=stylesheet]')].map(x=>x.href)")
            scoped=[x for x in hrefs if '/art/styles/' in x]
            r={'pack':pack,'side':side,'styles':hrefs,'scoped':scoped}
            if side=='candidate':
                assert len(scoped)==1,scoped
                res=c.request.get(scoped[0]);body=res.body();sha=hashlib.sha256(body).hexdigest()
                assert res.status==200 and sha[:24] in scoped[0] and 'immutable' in res.headers.get('cache-control','') and 'text/css' in res.headers.get('content-type',''),(scoped,res.status,res.headers,sha)
                r.update(bytes=len(body),sha256=sha,cache_control=res.headers.get('cache-control'),mime=res.headers.get('content-type'))
                # Actual warm navigation request timing; browser cache may still revalidate.
                page.reload(wait_until='load')
                r['warm']=page.evaluate("(url)=>performance.getEntriesByName(url).map(x=>({transfer:x.transferSize,encoded:x.encodedBodySize,decoded:x.decodedBodySize}))",scoped[0])
            rows.append(r);print('V8_EXTERNAL_CSS',json.dumps(r),flush=True)
    c.close();b.close()
(out/'external-css.json').write_text(json.dumps(rows,indent=2))

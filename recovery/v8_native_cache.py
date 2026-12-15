import json,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True);rows=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--host-resolver-rules=MAP api.github.com ~NOTFOUND'])
    # No Playwright network routing: routing disables HTTP cache.
    c=b.new_context(service_workers='block')
    page=c.new_page()
    for pack in ['doodles','blocks','profiles','bloom','stamps','pixels']:
        url='http://127.0.0.1:3001/library/'+pack
        def visit(phase):
            page.goto(url,wait_until='load')
            data=page.evaluate("""()=>{const link=[...document.querySelectorAll('link[rel=stylesheet]')].find(x=>x.href.includes('/art/styles/'));return {href:link?.href,entries:performance.getEntriesByName(link?.href||'').map(x=>({transfer:x.transferSize,encoded:x.encodedBodySize,decoded:x.decodedBodySize}))}}""")
            assert data['href'] and data['entries'],data
            r={'pack':pack,'phase':phase,**data}
            rows.append(r);print('V8_NATIVE_CACHE',json.dumps(r),flush=True)
            return r
        a=visit('first')
        page.goto('http://127.0.0.1:3001/robots.txt',wait_until='load')
        z=visit('second')
        assert a['href']==z['href']
    c.close();b.close()
(out/'native-cache.json').write_text(json.dumps(rows,indent=2))
print('V8_NATIVE_CACHE_SUMMARY',json.dumps({'cases':len(rows),'second_zero_transfer':sum(r['phase']=='second' and all(x['transfer']==0 for x in r['entries']) for r in rows)}),flush=True)

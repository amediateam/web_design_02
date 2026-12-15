import json,hashlib,os,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
base='http://127.0.0.1:3000'
# A controlled loopback server serves identical bytes under different response policies.
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import gzip
art=Path('public/art/doodles/still/winking.svg').read_bytes()
logo=Path('public/talvess-logo.svg').read_bytes()
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p=self.path.split('?')[0]
        if p=='/':
            body=b'<html><body>SVG isolation</body></html>';self.send_response(200);self.send_header('Content-Type','text/html')
        else:
            body=logo if 'logo' in p else art;self.send_response(200);self.send_header('Content-Type','image/svg+xml')
            if 'nosniff' in p:self.send_header('X-Content-Type-Options','nosniff')
            if 'csp' in p:self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; sandbox")
            if 'gzip' in p:body=gzip.compress(body);self.send_header('Content-Encoding','gzip')
        self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
srv=ThreadingHTTPServer(('127.0.0.1',3002),Handler);Thread(target=srv.serve_forever,daemon=True).start()
rows=[]
probe="""async (url)=>{let img=new Image();img.src=url;let outcome=await Promise.race([img.decode().then(()=>({ok:true})).catch(e=>({ok:false,error:String(e)})),new Promise(r=>setTimeout(()=>r({ok:false,error:'timeout'}),5000))]);return {...outcome,width:img.naturalWidth,height:img.naturalHeight}}"""
with sync_playwright() as p:
    for eng in ['firefox','chromium','webkit']:
        browser=getattr(p,eng).launch(headless=True)
        for mode in ['native','intercept']:
            c=browser.new_context(reduced_motion='reduce',viewport={'width':1440,'height':900},service_workers='block')
            if mode=='intercept':c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
            page=c.new_page();responses={};failed=[];console=[]
            page.on('response',lambda r:responses.update({r.url:{'status':r.status,'headers':r.headers}}) if '.svg' in r.url else None)
            page.on('requestfailed',lambda r:failed.append([r.url,r.failure]))
            page.on('console',lambda m:console.append(m.text) if m.type=='error' else None)
            for path in ['/','/sponsor']:
                page.goto(base+path,wait_until='load',timeout=30000)
                page.evaluate("Promise.race([Promise.allSettled([...document.images].map(i=>i.decode())),new Promise(r=>setTimeout(r,6000))])")
                imgs=page.evaluate("()=>[...document.images].map(i=>({src:i.currentSrc,complete:i.complete,w:i.naturalWidth,h:i.naturalHeight})).filter(i=>i.src)")
                r={'engine':eng,'mode':mode,'path':path,'images':len(imgs),'bad':[i for i in imgs if not i['w']],'failed':failed[:],'console':console[:],'responses':responses.copy()}
                rows.append(r);print('V6_FIREFOX_PAGE',json.dumps({k:v for k,v in r.items() if k!='responses'}),flush=True)
            if mode=='native':
                page.goto('http://127.0.0.1:3002/')
                for path in ['/plain.svg','/nosniff.svg','/csp.svg','/gzip.svg','/logo.svg','/logo-nosniff-csp-gzip.svg']:
                    x=page.evaluate(probe,path);r={'engine':eng,'fixture':path,**x};rows.append(r);print('V6_SVG_FIXTURE',json.dumps(r),flush=True)
                page.goto(base+'/sponsor')
                for path in ['/art/doodles/still/winking.svg','/talvess-logo.svg']:
                    for suffix in ['', '?v='+Path('public/art/version.txt').read_text().strip()]:
                        x=page.evaluate(probe,path+suffix);r={'engine':eng,'direct':path+suffix,**x};rows.append(r);print('V6_SVG_DIRECT',json.dumps(r),flush=True)
            c.close()
        browser.close()
(out/'svg-diagnosis.json').write_text(json.dumps(rows,indent=2))
srv.shutdown()

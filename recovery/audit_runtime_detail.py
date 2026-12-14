import json,hashlib,shutil,difflib,re
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
bases={'production':'https://winkfold.akoder.xyz','local':'http://127.0.0.1:3000'}
data={};fonts={};runtime={}
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('google-chrome') or shutil.which('google-chrome-stable') or shutil.which('chromium'))
    def ctx(base,reduce='reduce',width=1440,height=900):
        c=browser.new_context(viewport={'width':width,'height':height},device_scale_factor=1,color_scheme='light',reduced_motion=reduce,locale='en-US',timezone_id='UTC',service_workers='block')
        def route(r):
            u=urlparse(r.request.url)
            if r.request.method not in ('GET','HEAD') or (u.scheme in ('http','https') and u.netloc!=urlparse(base).netloc):r.abort()
            else:r.continue_()
        c.route('**/*',route);c.add_init_script("localStorage.setItem('theme','light')");return c
    for side,base in bases.items():
        data[side]={};fonts[side]={};runtime[side]={}
        c=ctx(base);page=c.new_page()
        def response(r):
            u=urlparse(r.url)
            if r.status==200 and u.netloc==urlparse(base).netloc and re.search(r'\.woff2?$',u.path):
                try:fonts[side][u.path]=hashlib.sha256(r.body()).hexdigest()
                except Exception:pass
        page.on('response',response)
        for path in ['/','/docs','/docs/boring-avatars-alternative','/library','/sponsor','/sponsor/checkout/title']:
            page.goto(base+path,wait_until='domcontentloaded',timeout=30000)
            page.evaluate('document.fonts.ready');page.wait_for_timeout(550)
            state=page.evaluate("""() => {
              const get=s=>document.querySelector(s)?.innerText?.replace(/\\s+/g,' ').trim() || '';
              const style=s=>{const e=document.querySelector(s);if(!e)return null;const c=getComputedStyle(e);return [c.fontFamily,c.fontSize,c.fontWeight,c.lineHeight]};
              return {body:get('body'),header:get('header'),main:get('main'),footer:get('footer'),fonts:[...document.fonts].filter(f=>f.status==='loaded').map(f=>[f.family,f.weight,f.style]).sort(),body_style:style('body'),h1_style:style('h1'),sponsor_booked:document.body.innerText.includes('This sponsor spot is already booked'),svg_count:document.querySelectorAll('svg').length}
            }""")
            data[side][path]=state
        c.close()
        c=ctx(base,'no-preference');page=c.new_page()
        page.goto(base+'/',wait_until='domcontentloaded',timeout=30000)
        page.wait_for_timeout(2000)
        stage=page.locator('.physics-field')
        sample="() => [...document.querySelectorAll('.physics-field .field-piece')].map(e=>({label:e.getAttribute('aria-label'),transform:e.style.transform,moving:e.hasAttribute('data-moving')}))"
        before=page.evaluate(sample)
        piece=page.locator('.physics-field .field-piece').first
        result={'stage_ready':stage.get_attribute('data-ready') is not None,'pieces':len(before)}
        try:
            piece.focus(timeout=5000);piece.press('Enter',timeout=5000)
            samples=[]
            for i in range(6):
                page.wait_for_timeout(120);samples.append(page.evaluate(sample))
            result['keyboard_toss_transform_changes']=any(s!=before for s in samples)
            result['moving_flag_observed']=any(x['moving'] for s in samples for x in s)
            result['active_animations']=page.evaluate('document.getAnimations().length')
        except Exception as e:result['physics_error']=str(e)[:400]
        page.screenshot(path=str(out/(side+'-physics.png')))
        runtime[side]['motion']=result;c.close()
        c=ctx(base,'reduce',390,844);page=c.new_page()
        page.goto(base+'/',wait_until='domcontentloaded',timeout=30000);page.wait_for_timeout(400)
        menu=page.get_by_role('button',name='Open navigation menu')
        result={}
        try:
            menu.click(timeout=5000);result['mobile_menu_open']=page.get_by_role('navigation',name='Mobile navigation').is_visible()
            page.get_by_role('navigation',name='Mobile navigation').get_by_role('link',name='Docs').click(timeout=5000)
            page.wait_for_url('**/docs',timeout=8000);result['client_navigation']=True
            result['theme_before']=page.evaluate('document.documentElement.className')
            page.locator('.wf-nav-theme').click(timeout=5000);page.wait_for_timeout(400);result['theme_after']=page.evaluate('document.documentElement.className')
        except Exception as e:result['error']=str(e)[:400]
        runtime[side]['mobile']=result;c.close()
    browser.close()
def changes(a,b):
    words_a=a.split();words_b=b.split();m=difflib.SequenceMatcher(None,words_a,words_b,autojunk=False)
    return [{'production':' '.join(words_a[i:j])[:250],'local':' '.join(words_b[k:l])[:250],'op':op} for op,i,j,k,l in m.get_opcodes() if op!='equal']
summary=[]
for path,a in data['production'].items():
    b=data['local'][path]
    d={'path':path,'main_equal':a['main']==b['main'],'header_equal':a['header']==b['header'],'body_equal':a['body']==b['body'],'header_changes':changes(a['header'],b['header'])[:6],'main_changes':changes(a['main'],b['main'])[:8],'body_changes':changes(a['body'],b['body'])[:8],'fonts_equal':a['fonts']==b['fonts'],'typography_equal':a['body_style']==b['body_style'] and a['h1_style']==b['h1_style'],'sponsor_booked':[a['sponsor_booked'],b['sponsor_booked']],'svg_counts':[a['svg_count'],b['svg_count']]}
    summary.append(d);print('DETAIL',json.dumps(d),flush=True)
font_summary={'production':len(set(fonts['production'].values())),'local':len(set(fonts['local'].values())),'exact_sha_matches':len(set(fonts['production'].values())&set(fonts['local'].values()))}
print('FONT_SUMMARY',json.dumps(font_summary),flush=True)
print('RUNTIME_SUMMARY',json.dumps(runtime),flush=True)
(out/'runtime-detail.json').write_text(json.dumps({'summary':summary,'fonts':fonts,'font_summary':font_summary,'runtime':runtime,'details':data},indent=2))

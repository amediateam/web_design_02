import json,collections
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('audit-output');out.mkdir(exist_ok=True)
base='http://127.0.0.1:3000';results=[]
def union_length(ranges):
    total=0;end=0
    for a,b in sorted(ranges):
        if b>end:total+=b-max(a,end);end=b
    return total
with sync_playwright() as p:
    browser=p.chromium.launch()
    for path in ['/','/docs','/library']:
        c=browser.new_context(viewport={'width':390,'height':844},reduced_motion='reduce')
        c.route('https://**/*',lambda r:r.abort());page=c.new_page();cdp=c.new_cdp_session(page)
        sheets={};cdp.on('CSS.styleSheetAdded',lambda e:sheets.update({e['header']['styleSheetId']:e['header']}))
        cdp.send('DOM.enable');cdp.send('CSS.enable');cdp.send('CSS.startRuleUsageTracking')
        page.goto(base+path,wait_until='load');page.wait_for_timeout(800)
        first=cdp.send('CSS.takeCoverageDelta')['coverage']
        page.evaluate("""async()=>{const h=document.documentElement.scrollHeight;for(let y=0;y<h;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,15))}scrollTo(0,0)}""")
        if path=='/library':
            page.locator('.wf-lib-shape-pill').last.click()
            page.locator('.wf-lib-avatar-trigger').first.click()
            page.get_by_role('dialog').first.wait_for();page.keyboard.press('Escape')
        elif path=='/docs':page.locator('.wf-docs-faq-item').first.locator('summary').click()
        else:page.locator('.wf-inline-face').click()
        page.locator('.wf-nav-theme').click();page.wait_for_timeout(500)
        second=cdp.send('CSS.stopRuleUsageTracking')['ruleUsage']
        rows=[]
        for sid,h in sheets.items():
            if not h.get('sourceURL','').startswith(base):continue
            try:source=cdp.send('CSS.getStyleSheetText',{'styleSheetId':sid})['text']
            except Exception:continue
            total=len(source.encode('utf-16-le'))//2
            def ranges(records):return [(max(0,r['startOffset']),min(total,r['endOffset'])) for r in records if r['styleSheetId']==sid and r['used']]
            a=union_length(ranges(first));b=union_length(ranges(first+second))
            rows.append({'url':h.get('sourceURL'),'total_units':total,'startup_used_units':a,'interaction_used_units':b})
        result={'route':path,'stylesheets':rows,'total_units':sum(r['total_units'] for r in rows),'startup_used_units':sum(r['startup_used_units'] for r in rows),'interaction_used_units':sum(r['interaction_used_units'] for r in rows)}
        results.append(result);print('V6_CSS_COVERAGE',json.dumps(result),flush=True);c.close()
    browser.close()
(out/'css-coverage.json').write_text(json.dumps(results,indent=2))
if not all(r['total_units']>0 and r['startup_used_units']>0 for r in results):raise SystemExit('Missing stylesheet denominator')

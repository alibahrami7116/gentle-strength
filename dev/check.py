"""Click through every screen of a built page in headless Chrome.
  python3 dev/check.py <path-to-built-index.html> [out.json]
Prints how many visible strings still contain Latin letters, the Persian
translator misses (fa build only) and any page errors."""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS="""()=>{const out=new Set();const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentElement;if(!p||p.closest('script,style'))continue;const t=n.nodeValue.trim();if(t&&/[A-Za-z]/.test(t))out.add(t)}
document.querySelectorAll('[aria-label],[title],[placeholder]').forEach(e=>['aria-label','title','placeholder'].forEach(a=>{const v=e.getAttribute(a);if(v&&/[A-Za-z]/.test(v))out.add(v.trim())}));
document.querySelectorAll('option').forEach(o=>{const t=o.textContent.trim();if(/[A-Za-z]/.test(t))out.add(t)});return [...out]}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':1280,'height':900}); S=set(); ERR=[]; pg.on('pageerror',lambda e:ERR.append(str(e)))
    async def grab(): 
        for t in await pg.evaluate(JS): S.add(t)
    base='file://'+__import__('os').path.abspath(sys.argv[1])
    await pg.goto(base+'#today'); await pg.wait_for_timeout(500)
    ids=await pg.evaluate("Object.keys(window.__EX||{})")
    levels=['start','beg','int','adv','gym']
    for lv in levels:
      await pg.goto(base+'#program'); await pg.wait_for_timeout(200)
      if await pg.query_selector(f'[data-lv={lv}]'): await pg.click(f'[data-lv={lv}]')
      await pg.wait_for_timeout(200); await grab()
      await pg.goto(base+'#today'); await pg.wait_for_timeout(200)
      for d in range(8): 
        await grab()
        await pg.click('[data-a=next]'); await pg.wait_for_timeout(60)
      for wk in range(0,8):
        await pg.goto(base+'#program'); await pg.wait_for_timeout(100)
        if await pg.query_selector(f'[data-wk="{wk}"]'): await pg.click(f'[data-wk="{wk}"]'); await pg.wait_for_timeout(80); await grab()
    for pace in ['relaxed','energetic','steady']:
      await pg.goto(base+'#today'); await pg.wait_for_timeout(150); await pg.click(f'.hero [data-pace={pace}]'); await pg.wait_for_timeout(150); await grab()
    for v in ['moves','cardio','progress','gear']:
      await pg.goto(base+'#'+v); await pg.wait_for_timeout(300); await grab()
    for sea in ['winter','spring','summer','autumn','auto']:
      await pg.goto(base+'#cardio'); await pg.wait_for_timeout(150); await pg.click(f'[data-sea={sea}]'); await pg.wait_for_timeout(150); await grab()
    # every move detail
    await pg.goto(base+'#moves'); await pg.wait_for_timeout(300)
    cards=await pg.evaluate("[...document.querySelectorAll('.card[data-open]')].map(c=>c.dataset.open)")
    for c in cards:
      await pg.click(f'.card[data-open={c}]'); await pg.wait_for_timeout(40); await grab(); await pg.click('[data-a=dtclose]')
    # filters
    for cat in ['warm','str','core','band','skill','db','gym','cardio','all']:
      await pg.click(f'[data-cat={cat}]'); await pg.wait_for_timeout(60); await grab()
    # sheets
    await pg.goto(base+'#today'); await pg.wait_for_timeout(200)
    await pg.click('[data-a=theme]'); await pg.wait_for_timeout(100); await grab(); await pg.click('[data-a=thclose]')
    await pg.click('[data-a=log]'); await pg.wait_for_timeout(100); await pg.select_option('#lgK','Cardio'); await grab(); await pg.click('[data-a=lgclose]')
    # player for start day and a seasonal session
    await pg.click('[data-a=start]'); await pg.wait_for_timeout(300)
    for i in range(30):
      await grab(); 
      if await pg.is_visible('#plSkip'): await pg.click('#plSkip')
      await pg.wait_for_timeout(40)
    await grab(); await pg.click('#plSnd'); await grab(); await pg.click('#plSnd'); await grab(); await pg.click('#plSnd')
    if await pg.query_selector('#plX'): await pg.click('#plX')
    await pg.goto(base+'#cardio'); await pg.wait_for_timeout(200); await pg.click('.cbox [data-a=sess]'); await pg.wait_for_timeout(200)
    for i in range(12): await grab(); await pg.click('#plSkip'); await pg.wait_for_timeout(40)
    await pg.click('#plX')
    # progress with data
    await pg.goto(base+'#progress'); await pg.wait_for_timeout(200); await pg.click('[data-a=logany]'); await pg.fill('#lgM','20'); await pg.fill('#lgN','test'); await pg.click('#lgF button[type=submit]'); await pg.wait_for_timeout(200)
    await pg.fill('#tP','5'); await pg.click('#tsF button[type=submit]'); await pg.wait_for_timeout(200); await grab()
    await pg.click('[data-a=copy]'); await pg.wait_for_timeout(100); await grab()
    await pg.goto(base+'#today'); await pg.wait_for_timeout(200); await pg.click('[data-a=round]') if await pg.query_selector('[data-a=round]') else None
    await pg.goto(base+'#program'); await pg.wait_for_timeout(200); await pg.click('[data-lv=start]'); await pg.wait_for_timeout(200)
    await pg.click('[data-wk="4"]'); await pg.wait_for_timeout(200); await pg.click('[data-day="30"]'); await pg.wait_for_timeout(300)
    await pg.click('[data-a=log]'); await pg.fill('#lgM','14'); await pg.click('#lgF button[type=submit]'); await pg.wait_for_timeout(800); await grab()
    await pg.click('[data-a=cyrepeat]'); await pg.wait_for_timeout(300); await grab()
    await pg.goto(base+'#progress'); await pg.wait_for_timeout(400); await grab()
    await pg.click('[data-a=theme]'); await pg.click('[data-fig=w]'); await pg.wait_for_timeout(200); await grab(); await pg.click('[data-a=thclose]'); await grab()
    json.dump(sorted(S),open(sys.argv[2] if len(sys.argv)>2 else '/tmp/strings.json','w'),ensure_ascii=False,indent=0)
    M=await pg.evaluate('[...(window.__faMiss||[])]'); json.dump(sorted(M),open('/tmp/miss.json','w'),ensure_ascii=False,indent=0); print('latin strings:',len(S),'translator misses:',len(M),M[:40],'errors:',ERR[:10]); await b.close()
asyncio.run(main())

import asyncio,sys,json
from playwright.async_api import async_playwright
B=sys.argv[1] if len(sys.argv)>1 else "http://127.0.0.1:18637/"; TAG=sys.argv[2] if len(sys.argv)>2 else 'qa'
PAGES=['index.html','property.html','weddings.html','pricing.html','gallery.html','reviews.html','faq.html','visit.html','events.html','nope.html']
S='/workspace/keeler-web19/shots/'
async def scroll(pg):
  h=await pg.evaluate('document.body.scrollHeight');y=0
  while y<h: y+=600; await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(120); h=await pg.evaluate('document.body.scrollHeight')
  await pg.wait_for_timeout(800)
async def main():
  out=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for vw in (1440,390):
      mob=vw<600
      for rm in (False,True):
        c=await b.new_context(viewport={'width':vw,'height':900 if not mob else 844},is_mobile=mob,has_touch=mob,reduced_motion='reduce' if rm else 'no-preference')
        await c.add_init_script("try{sessionStorage.setItem('kpDoors','1')}catch(e){}")
        for P in PAGES:
          pg=await c.new_page();errs=[];bad=[]
          pg.on('pageerror',lambda e:errs.append(str(e)[:120]));pg.on('console',lambda m:errs.append(m.text[:120]) if m.type=='error' else None)
          pg.on('response',lambda r:bad.append(f'{r.status} {r.url}') if r.status>=400 and not r.url.endswith('404.html') and not r.url.endswith('nope.html') else None)
          await pg.goto(B+P,wait_until='load');await scroll(pg)
          r=await pg.evaluate('''()=>{const imgs=[...document.images];const broken=imgs.filter(i=>i.complete&&i.naturalWidth==0&&!i.closest('.tlb')).map(i=>i.getAttribute('src'));
           const srcs=imgs.filter(i=>!i.closest('.portal__slides,.tlb,.pano,.toggle,[hidden]')).map(i=>(i.currentSrc||i.src).split('/').pop().replace('-sm',''));
           const dup=srcs.filter((s,k)=>srcs.indexOf(s)!=k);
           const sw=document.documentElement.scrollWidth;
           const wide=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>innerWidth+2&&getComputedStyle(e).position!='fixed'&&!e.closest('.strip,.marq,.marquee,.pano,.portal,[class*=track]')}).slice(0,4).map(e=>e.tagName+'.'+e.className);
           const hid=[...document.querySelectorAll('.r,.split,[data-r],h1,h2,p')].filter(e=>{const s=getComputedStyle(e);return s.opacity<0.05&&e.getBoundingClientRect().height>0&&!e.closest('[hidden],.doors,.tlb,dialog,.portal__slides')}).slice(0,5).map(e=>e.tagName+'.'+e.className+':'+(e.textContent||'').trim().slice(0,30));
           return {broken,dup:[...new Set(dup)],sw,wide,hid,h1:document.querySelectorAll('h1').length}}''')
          out.append(dict(vw=vw,rm=rm,p=P,errs=errs[:3],bad=bad[:3],**r))
          if not rm: await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(500);await pg.screenshot(path=f'{S}{TAG}-{P[:-5]}-{vw}.png')
          await pg.close()
        await c.close()
    # interactions (desktop + mobile)
    for vw in (1440,390):
      mob=vw<600
      c=await b.new_context(viewport={'width':vw,'height':900 if not mob else 844},is_mobile=mob,has_touch=mob)
      pg=await c.new_page();ie=[];pg.on('pageerror',lambda e:ie.append(str(e)[:150]))
      res={}
      await pg.goto(B,wait_until='load');await pg.wait_for_timeout(300)
      res['doors_visible']=await pg.locator('.doors').is_visible()
      await pg.wait_for_timeout(3200);res['doors_gone_3.5s']=not await pg.locator('.doors').is_visible()
      await pg.screenshot(path=f'{S}{TAG}-home-intro-done-{vw}.png')
      await pg.reload();await pg.wait_for_timeout(400);res['doors_once_per_session']=not await pg.locator('.doors').is_visible()
      if mob:
        await pg.click('.burger');await pg.wait_for_timeout(500);res['mmenu_open']=await pg.locator('#mmenu').is_visible()
        await pg.screenshot(path=f'{S}{TAG}-mmenu-{vw}.png')
        await pg.keyboard.press('Escape');await pg.wait_for_timeout(400);res['mmenu_esc']=not await pg.locator('#mmenu').is_visible()
      await pg.goto(B+'pricing.html',wait_until='load')
      t0=await pg.locator('#rtot').inner_text()
      await pg.locator('#builder input[value=coord]').check(force=True);await pg.wait_for_timeout(300)
      res['builder']=[t0,await pg.locator('#rtot').inner_text(),await pg.locator('#rdep').inner_text()]
      await pg.locator('#builder').scroll_into_view_if_needed();await pg.wait_for_timeout(1200);await pg.screenshot(path=f'{S}{TAG}-builder-{vw}.png')
      await pg.click('#rsend');await pg.wait_for_load_state('load');await pg.wait_for_timeout(600)
      res['est_url']=pg.url.split('/')[-1][:60]
      res['msg_prefill']=(await pg.locator('#inq [name=msg]').input_value())[:80]
      await pg.click('#inq button[type=submit]');await pg.wait_for_timeout(300)
      res['invalid_fields']=await pg.evaluate("[...document.querySelectorAll('#inq [aria-invalid=true]')].map(e=>e.name)")
      await pg.goto(B+'gallery.html',wait_until='load');await pg.wait_for_timeout(500)
      await pg.locator('.gal button').first.click();await pg.wait_for_timeout(600)
      res['lightbox']=await pg.locator('.tlb').is_visible()
      await pg.screenshot(path=f'{S}{TAG}-lightbox-{vw}.png')
      await pg.keyboard.press('ArrowRight');await pg.wait_for_timeout(300);await pg.keyboard.press('Escape');await pg.wait_for_timeout(400)
      res['lightbox_closed']=not await pg.locator('.tlb').is_visible()
      chips=pg.locator('[data-f]');n=await chips.count()
      if n>1:
        await chips.nth(1).click();await pg.wait_for_timeout(500)
        res['filter_visible']=await pg.evaluate("[...document.querySelectorAll('.gal figure, .gal li, .gal > *')].filter(e=>e.offsetParent).length")
      await pg.goto(B+'property.html',wait_until='load');pano=pg.locator('.pano')
      await pano.scroll_into_view_if_needed();await pg.wait_for_timeout(600)
      bx=await pano.bounding_box();before=await pg.evaluate("getComputedStyle(document.querySelector('.pano__strip')).transform+'|'+document.querySelector('.pano__strip').style.cssText")
      await pg.mouse.move(bx['x']+bx['width']/2,bx['y']+bx['height']/2);await pg.mouse.down();await pg.mouse.move(bx['x']+50,bx['y']+bx['height']/2,steps=8);await pg.mouse.up()
      after=await pg.evaluate("getComputedStyle(document.querySelector('.pano__strip')).transform+'|'+document.querySelector('.pano__strip').style.cssText")
      res['pano_moves']=before!=after
      await pg.screenshot(path=f'{S}{TAG}-pano-{vw}.png')
      res['errors']=ie
      out.append(dict(vw=vw,interactions=res))
      await c.close()
    await b.close()
  for o in out:
    if 'interactions' in o: print(o['vw'],json.dumps(o['interactions']));continue
    issues={k:o[k] for k in ('errs','bad','broken','dup','wide','hid') if o[k]}
    if o['sw']>o['vw']: issues['sw']=o['sw']
    if o['h1']!=1: issues['h1']=o['h1']
    print(o['vw'],'RM' if o['rm'] else '  ',o['p'],issues or 'ok')
asyncio.run(main())

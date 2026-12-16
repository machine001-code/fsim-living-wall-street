"""Exercise three independent slots via actual UI with injected storage."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FSIM_SCREENSHOT_DIR',str(ROOT/'artifacts')));OUT.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 pg=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);pg.set_default_timeout(7000);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept())
 pg.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
 pg.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 click=lambda a:pg.locator('[data-action='+a+']:not([disabled])').first.click()
 select=lambda i:pg.locator(f'[data-action=selectSlot][data-args="[{i}]"]').click()
 key='fsim-living-wall-street-v1'
 read=lambda i:pg.evaluate('k=>JSON.parse(localStorage.getItem(k))',key if i==1 else key+'-slot-'+str(i))
 make=lambda name:pg.evaluate('name=>FSIM.newGame({seed:19,name,bg:"college",school:"lakeside",route:"ib",department:"ma",firm:"meridian",horizon:12})',name)
 first=make('Legacy Career');pg.evaluate('([k,g])=>localStorage.setItem(k,JSON.stringify(g))',[key,first]);click('language');click('language');assert pg.locator('[data-action=selectSlot]').count()==3
 for i,name in [(2,'Second Career'),(3,'Third Career')]:
  select(i);g=make(name);pg.locator('#file').set_input_files({'name':f'career-{i}.json','mimeType':'application/json','buffer':json.dumps(g).encode()});pg.wait_for_function('([k,n])=>JSON.parse(localStorage.getItem(k))?.name===n',arg=[key+'-slot-'+str(i),name]);click('quickQuarter');assert read(i)['q']==1;assert read(1)==first;click('home')
 select(2);assert read(2)['name']=='Second Career';assert read(3)['name']=='Third Career';click('resume');click('quickQuarter');assert read(2)['q']==2 and read(3)['q']==1 and read(1)==first;click('home');select(1);click('resume');assert read(1)['name']=='Legacy Career';click('home');select(3);pg.locator('.save-slots').scroll_into_view_if_needed();pg.screenshot(path=str(OUT/'fsim-v013-slots.png'));assert not errs,errs
 print('PASS: legacy slot 1 retained, actual JSON imports and career progression in slots 2/3, selection and resume isolation, three career summaries; injected localStorage.')
 b.close()

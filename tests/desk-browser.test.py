from playwright.sync_api import sync_playwright
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 native=False
 try:
  page.goto((ROOT/'index.html').as_uri(),timeout=4000)
  native=page.evaluate("typeof FSIM !== 'undefined' && (()=>{try{localStorage.setItem('probe','1');return localStorage.getItem('probe')==='1'}catch{return false}})()")
 except Exception: pass
 if not native:
  page.close();page=b.new_page(viewport={'width':1440,'height':1000});page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
  page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 key='fsim-living-wall-street-v1';read=lambda:page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 for route,firm in [('am','harbor'),('quant','axis'),('ib','cedar'),('pe','oak')]:
  if not native and page.get_by_role('button',name='主菜单',exact=True).count():page.get_by_role('button',name='主菜单',exact=True).click()
  page.evaluate("([route,firm])=>{localStorage.setItem('fsim-lang','zh');let s=FSIM.newGame({seed:42,route,firm,bg:'mfe',school:'northbridge',horizon:12});localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s))}",[route,firm])
  if native:page.reload()
  else:
   page.get_by_role('button',name='English',exact=True).click();page.get_by_role('button',name='中文',exact=True).click()
  page.get_by_role('button',name='继续游戏').click()
  page.get_by_role('button',name='进入决策中心 →').click();assert page.get_by_role('heading',name='业务决策中心',exact=True).is_visible()
  assert page.locator('[data-action=setDeskBudget]:disabled').count()==4
  page.locator('[data-action=setDeskPolicy]:not([disabled])').first.click();assert read()['desk']['policy']!='standard'
  assert page.locator('.opportunity').count()==2 and page.locator('[data-action=chooseCase]').count()==4
  if route=='quant' and os.environ.get('FSIM_SCREENSHOTS'):page.screenshot(path='/mnt/data/fsim-v06-desk.png',full_page=True)
  before=read();page.locator('[data-action=chooseCase]').nth(2 if route=='am' else 0).click();after=read();assert after['ap']<before['ap'] and after['desk']['pending'];assert page.locator('[data-action=chooseCase]').count()==0
  page.get_by_role('button',name='项目中心',exact=True).click();page.locator('[data-action=openProject]:not([disabled])').first.click();pr=read()['projects'][0];page.locator('[data-action=projectDesign][data-args*=pilot]').click();assert read()['projects'][0]['design']=='pilot';page.locator('[data-action=specialistWork][data-args*=rigor]').click();assert read()['projects'][0]['tactics'][0]['option']=='rigor';assert page.locator('[data-action=projectDesign]').count()==0
  if route=='quant' and os.environ.get('FSIM_SCREENSHOTS'):page.locator('.project-choice').first.screenshot(path='/mnt/data/fsim-v06-project.png')
  page.get_by_role('button',name='总览',exact=True).click();page.get_by_role('button',name='执行计划并结算季度 →').click();assert read()['q']==1 and len(read()['desk']['history'])==1 and read()['desk']['pending'] is None
  page.get_by_role('button',name='进入决策中心 →').click();assert page.get_by_role('heading',name='部门经营账本').is_visible();assert page.get_by_role('heading',name='业务案例记录').is_visible()
  if route=='ib' and os.environ.get('FSIM_SCREENSHOTS'):page.get_by_role('heading',name='部门经营账本').locator('..').screenshot(path='/mnt/data/fsim-v06-ledger.png')
  page.get_by_role('button',name='English',exact=True).click();assert page.get_by_role('heading',name='Business decision desk',exact=True).is_visible();page.get_by_role('button',name='中文',exact=True).click()
  page.get_by_role('button',name='主菜单',exact=True).click();page.get_by_role('button',name='继续游戏').click();assert read()['q']==1 and len(read()['desk']['history'])==1
  print('PASS: '+route+' business policy, case selection, project scope, specialist action, settlement, ledger, bilingual and resume')
 # Management level UI and persistence
 page.evaluate("()=>{let s=FSIM.newGame({seed:42,route:'quant',firm:'axis',bg:'mfe',school:'northbridge',horizon:12});s.rank=2;localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s))}");page.get_by_role('button',name='主菜单',exact=True).click();# menu saves old in-memory state; seed after menu
 page.evaluate("()=>{let s=FSIM.newGame({seed:42,route:'quant',firm:'axis',bg:'mfe',school:'northbridge',horizon:12});s.rank=2;localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s))}");page.get_by_role('button',name='继续游戏').click();page.get_by_role('button',name='进入决策中心 →').click();page.locator('[data-action=setDeskBudget][data-args*=research]').click();assert read()['desk']['budget']=='research';page.locator('[data-action=chooseCase]').first.click();assert page.locator('[data-action=setDeskBudget]:disabled').count()==4
 if native:page.reload();page.get_by_role('button',name='继续游戏').click();assert read()['desk']['budget']=='research' and read()['desk']['pending']
 assert not errors,errors
 print('PASS: management budget lock; '+('native file-origin storage/reload' if native else 'injected browser storage (native file origin unavailable)'))
 b.close()

from playwright.sync_api import sync_playwright
from pathlib import Path
import os, json
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FSIM_SCREENSHOT_DIR',str(ROOT/'artifacts')));OUT.mkdir(exist_ok=True,parents=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.set_default_timeout(7000)
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 click=lambda a:page.locator('[data-action='+a+']:not([disabled])').first.click()
 nav=lambda x:page.get_by_role('button',name=x,exact=True).first.click()
 read=lambda:page.evaluate("JSON.parse(localStorage.getItem('fsim-living-wall-street-v1'))")
 opts={'seed':2,'bg':'college','school':'lakeside','route':'ib','department':'ma','firm':'meridian','profile':{'major':'finance','prior':'meridian','priorDept':'ma','years':2,'talents':{'valuation':3,'deal':3}},'horizon':40}
 def setup(o,first=False,management=False):
  if not first:click('home')
  page.evaluate('''([o,m])=>{let s=FSIM.newGame(o);if(m){while(!FSIM.leadershipInfo(s).eligible&&s.q<24)FSIM.quickQuarter(s);if(!FSIM.leadershipInfo(s).eligible)throw Error('no eligible management fixture');}localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s))}''',[o,management])
  click('language');click('language');click('resume')
 def check():
  assert page.evaluate("FSIM.inspectSave(JSON.parse(localStorage.getItem('fsim-living-wall-street-v1')))")
 setup(opts,True);assert page.get_by_role('heading',name='先决策，再执行',exact=True).count();page.screenshot(path=str(OUT/'fsim-v012-overview.png'),full_page=False)
 nav('职业市场');page.locator('#mobilityDept').select_option('strategy');page.screenshot(path=str(OUT/'fsim-v012-career.png'),full_page=False);page.locator('[data-action=mobilityApply][data-args*=stratagem]:not([disabled])').click();check();nav('总览');click('quickQuarter');assert read()['q']==1
 nav('职业市场');a=read()['mobility']['applications'][0];assert a['status']=='interview';answers=page.evaluate('(id)=>FSIM.mobilityQuestions(JSON.parse(localStorage.getItem("fsim-living-wall-street-v1")),id).map(q=>q[3])',a['id']);
 for i,v in enumerate(answers):page.locator(f'[data-action=mobAnswer][data-args="[{a["id"]},{i},{v}]"]').click()
 click('mobSubmit');assert read()['mobility']['applications'][0]['status']=='offer';click('mobilityNegotiate');page.screenshot(path=str(OUT/'fsim-v012-offer.png'),full_page=False);click('mobilityAccept');assert read()['department']['id']=='strategy';check();nav('个人履历');assert page.get_by_text('Stratagem Consulting',exact=True).count();nav('职业市场');click('resign');assert read()['mobility']['gaps'][-1]['end'] is None;nav('总览');assert page.get_by_role('heading',name='职业空档',exact=True).count();page.screenshot(path=str(OUT/'fsim-v012-break.png'),full_page=False);prior=read()['cash'];click('quickQuarter');assert read()['cash']==round(prior-12,2);assert read()['last']['salary']==0;check();nav('个人履历');assert page.get_by_text('求职中 · 曾任',exact=False).count();page.screenshot(path=str(OUT/'fsim-v012-cv-break.png'),full_page=False)
 # Reload through the game's menu/save entry: preserve career gap and past CV.
 click('home');click('resume');assert read()['mobility']['gaps'][-1]['end'] is None;nav('职业市场');page.locator('#mobilityDept').select_option('ma');assert page.locator('[data-action=mobilityApply]:not([disabled])').count();check()
 setup({**opts,'seed':12},management=True);nav('团队管理');assert page.get_by_role('heading',name='四季度经营责任书',exact=True).count();page.locator('[data-action=startMandate][data-args*=growth]:not([disabled])').click();assert read()['mobility']['leadership']['active']['id']=='growth';page.screenshot(path=str(OUT/'fsim-v012-mandate.png'),full_page=False);start=read()['q'];nav('总览');click('quickQuarter');nav('团队管理');assert read()['q']==start+1;assert page.get_by_text('1/4Q',exact=False).count();check();click('language');assert page.get_by_role('heading',name='Four-quarter operating mandate',exact=True).count();assert not errors,errors
 print('PASS: decision inbox, role filter, specialist external interview, negotiated offer, cross-department CV, resignation, unpaid quarter, menu resume, management mandate, budget progress, English toggle. Mocked localStorage; actual UI events.')
 b.close()

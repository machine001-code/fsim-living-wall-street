"""Actual UI actions; use an injected document and in-memory storage because the test Chromium blocks local file navigation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FSIM_SCREENSHOT_DIR',str(ROOT/'artifacts')));OUT.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 pg=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);pg.set_default_timeout(7000);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept())
 pg.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
 pg.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 click=lambda a:pg.locator('[data-action='+a+']:not([disabled])').first.click()
 nav=lambda label:pg.get_by_role('button',name=label,exact=True).first.click()
 read=lambda:pg.evaluate("JSON.parse(localStorage.getItem('fsim-living-wall-street-v1'))")
 valid=lambda:pg.evaluate("FSIM.inspectSave(JSON.parse(localStorage.getItem('fsim-living-wall-street-v1')))")
 base={'seed':12,'bg':'college','school':'lakeside','route':'ib','department':'ma','firm':'meridian','profile':{'major':'finance','prior':'meridian','priorDept':'ma','years':3,'talents':{'valuation':3,'deal':3,'risk':3}},'horizon':40,'goal':'founder'}
 def setup(kind,first=False):
  if not first:click('home')
  opts=base if kind=='advisory' else {**base,'route':'am','department':'multi','firm':'north','profile':{**base['profile'],'prior':'north','priorDept':'multi'}}
  pg.evaluate('''([o,k])=>{let s=FSIM.newGame(o);while(s.q<36&&!FSIM.founderEligibility(s,k).eligible)FSIM.quickQuarter(s);if(!FSIM.founderEligibility(s,k).eligible)throw Error('no launch eligibility');localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s));}''',[opts,kind]);click('language');click('language');click('resume');nav('独立创业');pg.locator('#ventureName').fill('Elm Advisory' if kind=='advisory' else 'Cedar Ridge Assets');assert pg.get_by_role('heading',name='独立创业',exact=True).count();pg.screenshot(path=str(OUT/'fsim-v013-launch.png'));pg.locator('[data-action=startVenture][data-args*="'+kind+'"]:not([disabled])').click();assert read()['ventures'][-1]['type']==kind;assert pg.get_by_role('heading',name='创始人经营工作台',exact=True).count();assert valid()
 setup('advisory',True)
 for i in range(5):
  pg.locator('[data-action=venturePitch][data-args*=discount]:not([disabled])').first.click();click('quickQuarter');assert valid()
 v=read()['ventures'][0];assert sum(x['deliveries'] for x in v['history'])>=1
 pg.screenshot(path=str(OUT/'fsim-v013-advisory.png'));pg.locator('section.card').filter(has=pg.get_by_role('heading',name='季度经营账本',exact=True)).scroll_into_view_if_needed();pg.screenshot(path=str(OUT/'fsim-v013-ledger.png'))
 nav('个人履历');assert pg.get_by_text('Elm Advisory',exact=True).count();assert pg.get_by_text('自主经营',exact=False).count();pg.screenshot(path=str(OUT/'fsim-v013-cv.png'))
 click('home');click('resume');assert pg.get_by_role('heading',name='创始人经营工作台',exact=True).count();assert valid();assert read()['ventures'][0]['name']=='Elm Advisory'
 setup('fund')
 for i in range(5):
  pg.locator('[data-action=venturePitch][data-args*=discount]:not([disabled])').first.click()
  if read()['ventures'][0]['clients']:break
  click('quickQuarter')
 assert read()['ventures'][0]['clients'];pg.locator('[data-action=ventureTilt][data-args*=riskOn]:not([disabled])').click();click('quickQuarter');assert valid();v=read()['ventures'][0];assert v['history'][-1]['turnover']==10;assert v['history'][-1]['revenue']>0
 pg.screenshot(path=str(OUT/'fsim-v013-fund.png'));pg.get_by_role('heading',name='客户投资委托',exact=True).scroll_into_view_if_needed();pg.screenshot(path=str(OUT/'fsim-v013-allocation.png'))
 click('language');assert pg.get_by_role('heading',name='Founder workspace',exact=True).count();pg.get_by_role('heading',name='Tactical allocation within the mandate',exact=True).scroll_into_view_if_needed();pg.screenshot(path=str(OUT/'fsim-v013-fund-en.png'));click('language');click('closeVenture');assert read()['ventures'][0]['status']=='closed';assert valid();nav('职业市场');assert pg.get_by_role('heading',name='职业市场',exact=True).count()
 # Use earned experience, not manually inflated numbers, to exercise specialist choice.
 click('home');pg.evaluate('''()=>{let s=FSIM.newGame({seed:42,bg:'mfe',school:'northbridge',undergrad:'crown',route:'quant',department:'alpha',firm:'axis',profile:{major:'math',prior:'axis',priorDept:'alpha',years:3,talents:{quant:3,risk:2,markets:2}},horizon:40});while(s.q<32&&!FSIM.expertInfo(s).eligible){if(s.q%2===0){let t=FSIM.departmentTasks(s).find(t=>FSIM.taskInfo(s,t.id,'deep')?.enabled);if(t)FSIM.departmentWork(s,t.id,'deep');}FSIM.quickQuarter(s,'expert');}if(!FSIM.expertInfo(s).eligible)throw Error('expert unavailable');localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s))}''');click('language');click('language');click('resume');nav('职业市场');click('chooseExpert');assert read()['expertTracks'][-1]['end'] is None;assert valid();pg.get_by_role('heading',name='专家路线与管理路线',exact=True).scroll_into_view_if_needed();pg.screenshot(path=str(OUT/'fsim-v013-expert.png'));nav('个人履历');assert pg.get_by_text('资深专业专家',exact=False).count() or pg.get_by_text('首席专业专家',exact=False).count();assert not errs,errs
 print('PASS: launch gates, actual UI client pitch and delivery, founder CV, save/menu resume, fund tactical allocation and fee income, bilingual page, closure, career market re-entry, earned specialist appointment. Simulated localStorage; native file navigation blocked by browser policy.')
 b.close()

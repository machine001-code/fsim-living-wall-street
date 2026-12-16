from playwright.sync_api import sync_playwright
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FSIM_SCREENSHOT_DIR',str(ROOT/'artifacts')));OUT.mkdir(exist_ok=True,parents=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').is_file() else None),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.set_default_timeout(5000)
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 click=lambda a:page.locator('[data-action='+a+']:not([disabled])').first.click()
 nav=lambda x:page.get_by_role('button',name=x,exact=True).first.click()
 read=lambda:page.evaluate("JSON.parse(localStorage.getItem('fsim-living-wall-street-v1'))")
 def setup(expr,first=False):
  if not first:click('home')
  page.evaluate('''(expr)=>{let s=FSIM.newGame(expr);localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s))}''',expr)
  # home screen is rendered before fixture is placed in localStorage; refresh its language twice
  click('language');click('language');click('resume')
 setup({'seed':1,'bg':'mfe','school':'northbridge','undergrad':'crown','route':'quant','department':'alpha','firm':'axis','profile':{'major':'math','talents':{'quant':3,'risk':2}},'horizon':12},True)
 nav('项目中心');page.locator('[data-action=openProject]').first.click();page.locator('[data-action=configureProject]').first.click();click('labOpen');assert page.get_by_role('heading',name='36个月样本内表现',exact=True).count()
 page.locator('#lab-rebalance').select_option('3');page.locator('#lab-size').select_option('25');before=read();page.screenshot(path=str(OUT/'fsim-v011-quant-preview.png'),full_page=True);click('submitQuantLab');after=read();assert len(after['lab']['records'])==1;assert before['ap']-1==after['ap'];assert page.get_by_text('12个月留出样本净值 · 已冻结').count();assert page.locator('.lab-record').first.get_attribute('open') is not None
 page.screenshot(path=str(OUT/'fsim-v011-quant-result.png'),full_page=True);nav('项目中心');assert page.get_by_text('已冻结专业分析',exact=False).count();nav('个人履历');assert page.get_by_text('因子验证研究',exact=False).count()
 setup({'seed':11,'bg':'mfe','school':'northbridge','route':'am','department':'fixed','firm':'silver','profile':{'major':'math','talents':{'markets':2,'risk':2}},'horizon':12});nav('专业研究工作台');page.locator('#lab-issuer').select_option('fjord');page.locator('#lab-maturity').select_option('10');page.locator('#lab-spreadShock').select_option('200');assert page.get_by_text('修正久期',exact=True).count();page.screenshot(path=str(OUT/'fsim-v011-bonds.png'),full_page=True);click('submitBondLab');assert read()['lab']['records'][0]['model']['maturity']==10;assert read()['lab']['records'][0]['model']['spreadShock']==200;nav('总览');click('quickQuarter');assert read()['q']==1
 setup({'seed':22,'bg':'college','school':'lakeside','route':'pe','firm':'granite','department':'buyout','profile':{'major':'finance','prior':'granite','priorDept':'buyout','years':2,'talents':{'valuation':3,'deal':3}},'horizon':12});nav('项目中心');page.locator('[data-action=openProject]').first.click();click('labOpen');page.locator('#lab-multiple').select_option('8');page.locator('#lab-leverage').select_option('3');page.locator('#lab-stake').select_option('5');assert page.get_by_text('五年下行 MOIC / IRR',exact=True).count();page.screenshot(path=str(OUT/'fsim-v011-deal.png'),full_page=True);click('submitDealLab');assert read()['lab']['records'][0]['model']['kind']=='lbo';assert read()['lab']['records'][0]['model']['stake']==5
 click('language');assert page.get_by_role('heading',name='Professional research lab',exact=True).count();assert not errors,errors
 print('PASS: project-to-lab navigation, actual model controls, quant holdout freeze, CV evidence, bond repricing, PE model and frozen assumptions, English toggle, quarter settlement. Injected local storage.')
 b.close()

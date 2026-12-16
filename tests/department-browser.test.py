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
 except Exception:pass
 if not native:
  page.close();page=b.new_page(viewport={'width':1440,'height':1000});page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})");page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 page.set_default_timeout(3500)
 select=lambda id,value:page.locator('#'+id).select_option(value)
 key='fsim-living-wall-street-v1';read=lambda:page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 assert page.locator('#major option').count()==36
 select('major','history');assert page.locator('#school option[value=northbridge]').count()==0
 select('bg','phd');select('graduateSubject','history');assert page.locator('#school option[value=northbridge]').count()==0
 select('bg','mba');assert page.locator('[data-action=start]').is_disabled();select('bg','college')
 select('major','physics');select('school','northbridge');select('bg','phd');select('graduateSubject','physics');select('school','northbridge');select('route','quant');select('department','qdev');select('firm','axis');select('prior','axis');select('priorDept','qdev');select('years','2');select('intern1','axis');select('internDept1','qdata');page.locator('[data-action=autoTalents]').click();assert page.locator('[data-action=start]').is_enabled();page.screenshot(path='/mnt/data/fsim-v08-home.png',full_page=True)
 page.locator('[data-action=start]').click();assert page.locator('.firm-choice').count()==4;page.locator('[data-action=submitApplications]').click();page.locator('[data-action=answerInterview]').nth(1).click();page.locator('[data-action=answerInterview]').nth(3).click();page.locator('[data-action=submitInterview]').click();assert page.locator('[data-action=acceptEntry]').count()==1;page.locator('[data-action=acceptEntry]').click();assert read()['department']['id']=='qdev';assert read()['rank']==1;assert page.locator('[data-action=rebalance]').count()==0
 page.get_by_role('button',name='进入部门工作台 →').click();assert page.get_by_role('heading',name='部门工作台',exact=True).is_visible();page.screenshot(path='/mnt/data/fsim-v08-department.png',full_page=True);page.locator('[data-action=departmentWork]').nth(1).click();assert len(read()['department']['pending'])==1
 page.get_by_role('button',name='总览',exact=True).click();page.get_by_role('button',name='执行计划并结算季度 →').click();assert read()['q']==1 and read()['department']['history'];assert read()['last']['return'] is None
 page.get_by_role('button',name='个人履历',exact=True).click();assert page.get_by_text('博士 · 物理学',exact=True).count()>=1;assert page.get_by_text('研究数据工程实习生',exact=False).count()>=1;page.screenshot(path='/mnt/data/fsim-v08-cv.png',full_page=True)
 page.get_by_role('button',name='金融市场',exact=True).click();assert page.locator('[data-action=allocation]').count()==0
 page.get_by_role('button',name='职业市场',exact=True).click();assert page.get_by_role('heading',name='内部转岗',exact=True).is_visible();assert page.locator('[data-action=requestTransfer]').count()==5
 page.get_by_role('button',name='English',exact=True).click();assert page.get_by_role('heading',name='Department transfer',exact=True).is_visible();page.get_by_role('button',name='中文',exact=True).click();page.get_by_role('button',name='主菜单',exact=True).click();page.get_by_role('button',name='继续游戏',exact=True).click();assert read()['q']==1
 assert not errors,errors
 print('PASS: major/school filtering, invalid MBA blocked, physics PhD, previous department, internship, specialist recruitment, role permissions, specialist work, CV, internal transfer screen, language switch and resume; '+('native storage' if native else 'injected storage'))
 b.close()

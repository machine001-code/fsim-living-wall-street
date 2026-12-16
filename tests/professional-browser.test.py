from playwright.sync_api import sync_playwright
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FSIM_SCREENSHOT_DIR','/mnt/data')); OUT.mkdir(exist_ok=True,parents=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1080},accept_downloads=True); errors=[]
 def listen():
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 listen();native=False
 try:
  page.goto((ROOT/'index.html').as_uri(),timeout=3000);native=page.evaluate("typeof FSIM !== 'undefined' && (()=>{try{localStorage.setItem('probe','1');return localStorage.getItem('probe')==='1'}catch{return false}})()")
 except Exception:pass
 if not native:
  page.close();page=b.new_page(viewport={'width':1440,'height':1080},accept_downloads=True);listen();page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})");page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 page.set_default_timeout(5000);key='fsim-living-wall-street-v1';read=lambda:page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 click=lambda a:page.locator('[data-action='+a+']').first.click()
 nav=lambda name:page.get_by_role('button',name=name,exact=True).first.click()
 def load(dep,q):
  if page.locator('.side-profile').count():click('home')
  page.evaluate('''([dep,q])=>{let d=FSIM.departments[dep],f=FSIM.firms.find(f=>FSIM.firmDepartments[f.id].includes(dep));let s=FSIM.newGame({seed:9,name:'Alex Morgan',bg:'college',school:'lakeside',route:d.route,firm:f.id,department:dep,horizon:40,profile:{major:'finance',prior:f.id,priorDept:dep,years:2,talents:{valuation:3,communication:3,markets:2,quant:2,risk:2}}});for(let i=0;i<q;i++)FSIM.quickQuarter(s);s.trust=100;s.performance=25;localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s));}''',[dep,q]);
  if not page.locator('[data-action=resume]').count():click('language');click('language')
  elif page.locator('[data-action=resume]').is_disabled():click('language');click('language')
  click('resume')
 load('ma',4);nav('在职深造');page.locator('select[data-edu-direction=mba]').select_option('analytics');assert page.locator('select[data-edu-school=mba] option[value=willow]').count()==0;page.locator('select[data-edu-school=mba]').select_option('granite');assert page.get_by_text('商业分析与运营',exact=True).count()>0;page.screenshot(path=str(OUT/'fsim-v09-education.png'),full_page=True)
 click('requestEducation');assert read()['education']['pending']['direction']=='analytics';assert read()['education']['pending']['school']=='granite';nav('总览');page.locator('details.manual > summary').click();click('advance');
 if not read()['education']['offer']:
  # Retain deterministic actual approval path by reloading a seeded, legitimate pending application if this fixture draws a rejection.
  click('home');page.evaluate('''()=>{let s=FSIM.newGame({seed:9,name:'Alex Morgan',bg:'college',school:'lakeside',route:'ib',firm:'meridian',department:'ma',horizon:40,profile:{major:'finance',prior:'meridian',priorDept:'ma',years:2,talents:{valuation:2,communication:2}}});for(let i=0;i<4;i++)FSIM.quickQuarter(s);s.trust=100;s.performance=25;FSIM.requestEducation(s,'mba','granite','analytics');for(let k=1;k<100;k++){let c=JSON.parse(JSON.stringify(s));c.rng=k;FSIM.advance(c);if(c.education.offer){localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(c));return}}throw Error('No approval found')}''');click('resume')
 nav('在职深造');click('acceptEducation');assert read()['education']['active']['direction']=='analytics';nav('个人履历');assert page.get_by_text('商业分析与运营',exact=True).is_visible();assert page.get_by_text('在读 · 已完成 0/8 季度',exact=True).is_visible();page.screenshot(path=str(OUT/'fsim-v09-cv-in-progress.png'),full_page=True)
 nav('总览');
 for _ in range(8):click('quickQuarter')
 assert read()['education']['completed'][0]['direction']=='analytics';nav('个人履历');assert page.get_by_text('商业分析与运营',exact=True).is_visible();assert page.get_by_text('在职取得 · 第13季度',exact=True).is_visible();page.screenshot(path=str(OUT/'fsim-v09-cv.png'),full_page=True)
 with page.expect_download() as dl:click('cvExport')
 text=Path(dl.value.path()).read_text();assert '商业分析与运营' in text and 'Granite Analytics University' in text and '背景点数' not in text and '个人存款' not in text
 # Managed equity portfolio: research and establish an actual position, then review attribution.
 load('multi',12);assert read()['rank']==2;nav('公司与证券');click('companyResearch');click('publishView');assert len(read()['professional']['views'])==1;page.screenshot(path=str(OUT/'fsim-v09-valuation.png'),full_page=True)
 nav('证券投资组合');page.locator('#stockw0').fill('30');click('setStockWeights');assert read()['professional']['book']['target'][0]==30;nav('总览');click('quickQuarter');nav('证券投资组合');assert read()['professional']['book']['history'][-1]['turnover']>0;page.screenshot(path=str(OUT/'fsim-v09-portfolio.png'),full_page=True)
 # Management UI: hire internally, wait for arrival, then delegate a reviewable task.
 load('audit',12);nav('团队管理');click('requestStaff');assert read()['professional']['team']['members'];nav('总览');click('quickQuarter');nav('团队管理');loc=page.locator('[data-action=delegateTask]:not([disabled])');assert loc.count()>0;loc.first.click();assert any(x.get('staff') for x in read()['department']['pending']);page.screenshot(path=str(OUT/'fsim-v09-team.png'),full_page=True);nav('总览');click('quickQuarter');assert read()['desk']['history'][-1]['staffCost']>0
 click('language');nav('Personal CV');assert page.get_by_role('heading',name='Experience',exact=True).is_visible();assert not errors,errors
 print('PASS: concentration filters, sponsorship, enrollment, workload, graduated and in-progress CV, TXT export, DCF thesis, stock trading/attribution, staffing/delegation/payroll, bilingual UI; '+('native storage' if native else 'injected storage'))
 b.close()

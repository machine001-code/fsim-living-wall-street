from playwright.sync_api import sync_playwright
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]; OUT=Path(os.environ.get('FSIM_SCREENSHOT_DIR','/mnt/data'));OUT.mkdir(exist_ok=True,parents=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 page.set_default_timeout(4500)
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 click=lambda a:page.locator('[data-action='+a+']:not([disabled])').first.click()
 nav=lambda x:page.get_by_role('button',name=x,exact=True).first.click()
 read=lambda:page.evaluate("JSON.parse(localStorage.getItem('fsim-living-wall-street-v1'))")
 assert page.get_by_text('固定时间线：本科毕业于2020年6月。',exact=False).count()
 page.locator('#bg').select_option('mfe');page.locator('#major').select_option('math');page.locator('#route').select_option('quant');page.locator('#department').select_option('alpha');page.locator('#school').select_option('northbridge');page.locator('#firm').select_option('axis');click('autoTalents')
 assert page.get_by_text('2022年7月',exact=False).count()
 page.screenshot(path=str(OUT/'fsim-v010-home.png'),full_page=True)
 # Use regular recruitment buttons, not a synthetic accepted offer.
 start=page.locator('[data-action=startRecruit]');
 if start.count()==0:
  start=page.locator('[data-action=start]')
 if start.count()==0:
  start=page.get_by_role('button',name='进入招聘市场',exact=False)
 assert start.count(),page.locator('button').all_text_contents()[-30:]
 start.first.click();
 if page.locator('[data-action=submitApplications]').first.is_disabled():page.locator('[data-action=selectFirm]').first.click()
 click('submitApplications');
 for i in range(4):
  correct=page.evaluate(f"FSIM.departmentQuestions('alpha')[{i}][3]");page.locator('[data-action=answerInterview]').nth(i*3+correct).click()
 click('submitInterview');click('acceptEntry');assert read()['q']==0;assert read()['skills']['quant']==10
 nav('能力成长');page.screenshot(path=str(OUT/'fsim-v010-techniques.png'),full_page=True);assert page.get_by_role('heading',name='技术精进',exact=True).count()
 click('practiceTechnique');nav('项目中心');click('openProject');assert read()['projects'][0]['detail'];click('configureProject');page.screenshot(path=str(OUT/'fsim-v010-project.png'),full_page=True);click('projectWork');nav('个人履历');assert page.get_by_text('毕业于 2020年6月',exact=False).count();assert page.get_by_text('2022年7月',exact=False).count();page.screenshot(path=str(OUT/'fsim-v010-cv.png'),full_page=True)
 with page.expect_download() as dl:click('cvExport')
 assert '2020' in Path(dl.value.path()).read_text()
 # Existing legitimately seeded study fixture; exercise course selection and extra preparation UI.
 click('home');page.evaluate('''()=>{let s=FSIM.newGame({seed:9,bg:'college',school:'lakeside',route:'ib',firm:'meridian',department:'ma',horizon:40,profile:{major:'finance',prior:'meridian',priorDept:'ma',years:2,talents:{valuation:2,communication:2}}});for(let i=0;i<4;i++)FSIM.quickQuarter(s);s.trust=100;s.performance=25;FSIM.requestEducation(s,'mba','harbor','finance');for(let k=1;k<100;k++){let c=JSON.parse(JSON.stringify(s));c.rng=k;FSIM.advance(c);if(c.education.offer){FSIM.acceptEducation(c);localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(c));return}}throw Error('No approval')}''');click('resume');nav('在职深造');page.locator('[data-action=selectCourse]').nth(1).click();click('prepareCourse');assert read()['education']['active']['curriculum']['prep'];page.screenshot(path=str(OUT/'fsim-v010-coursework.png'),full_page=True);nav('总览');click('quickQuarter');assert len(read()['education']['active']['curriculum']['rows'])==1
 assert not errors,errors
 print('PASS: opening chronology, four-question recruitment, technique practice, project case choice, CV dates and TXT, coursework selection/preparation/settlement. Injected local storage.')
 b.close()

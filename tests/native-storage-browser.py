"""Run against an actual HTTP(S) deployment; no injected page content or storage shim.
Start `python -m http.server 8000`, then run with FSIM_QA_URL=http://127.0.0.1:8000/.
A blocked or failed navigation is a failed acceptance check, never replaced by injected storage.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
import json, os
URL=os.environ.get('FSIM_QA_URL','http://127.0.0.1:8000/')
OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output/native'));OUT.mkdir(parents=True,exist_ok=True)
KEY='fsim-living-wall-street-v1'
with TemporaryDirectory() as tmp, sync_playwright() as p:
 def context():
  args={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage'],'accept_downloads':True,'viewport':{'width':1366,'height':900}}
  if os.environ.get('CHROMIUM_PATH'):args['executable_path']=os.environ['CHROMIUM_PATH']
  elif Path('/usr/bin/chromium').exists():args['executable_path']='/usr/bin/chromium'
  return p.chromium.launch_persistent_context(tmp,**args)
 ctx=context();page=ctx.pages[0];errors=[]
 def setup():
  page.set_default_timeout(10000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.goto(URL,wait_until='domcontentloaded');assert page.evaluate("typeof FSIM==='object' && FSIM.VERSION==='1.0'")
 def click(a,args=None):
  ok=page.evaluate('''([a,args])=>{let e=[...document.querySelectorAll('[data-action]')].find(e=>e.dataset.action===a&&!e.disabled&&(args===null||JSON.stringify(JSON.parse(e.dataset.args))===JSON.stringify(args)));if(!e)return false;e.click();return true;}''',[a,args]);assert ok,(a,args);assert not errors,errors
 def read(k):return page.evaluate('(k)=>localStorage.getItem(k)',k)
 try:
  setup();assert page.evaluate("Object.prototype.toString.call(localStorage)==='[object Storage]'")
  click('starter',['alpha']);page.locator('#seed').fill('2020');click('startQuick');click('submitApplications');assert page.locator('.question').count()==5;page.locator('.question').nth(0).locator('button').nth(1).click();cp=read(KEY+'-recruit-1');assert cp
  page.reload(wait_until='domcontentloaded');click('continueRecruit');assert read(KEY+'-recruit-1')==cp
  # Finish this acceptance interview using the fixture answer key (not a manual playtest).
  for attempt in range(20):
   if page.locator('.question').count():
    a=page.evaluate('''k=>{let r=FSIM.restoreRecruitment(JSON.parse(localStorage.getItem(k)).checkpoint),a=r.applications.find(a=>a.status==='interview');return FSIM.entryQuestions(r,a.id).map(q=>q[3])}''',KEY+'-recruit-1');
    for i,x in enumerate(a):page.locator('.question').nth(i).locator('button').nth(x).click()
    click('submitInterview')
   if page.locator('[data-action=acceptEntry]').count():click('acceptEntry');break
   click('retryRecruit');click('selectFirm',['axis']);click('submitApplications')
  else:raise AssertionError('No offer in test fixture')
  click('quickQuarter');state=read(KEY);assert json.loads(state)['q']==1
  page.reload(wait_until='domcontentloaded');click('resume');assert read(KEY)==state;ctx.close();ctx=context();page=ctx.pages[0];setup();assert read(KEY)==state;click('resume');assert page.evaluate('(k)=>FSIM.inspectSave(JSON.parse(localStorage.getItem(k)))',KEY)
  with page.expect_download() as dl:click('saveExport')
  dest=OUT/'native-backup.json';dl.value.save_as(str(dest));assert json.loads(dest.read_text())==json.loads(state)
  click('home');click('selectSlot',[2]);page.locator('#file').set_input_files(str(dest));page.wait_for_function('(k)=>!!localStorage.getItem(k)',arg=KEY+'-slot-2');assert read(KEY)==state;assert json.loads(read(KEY+'-slot-2'))==json.loads(state);click('language');assert not errors,errors;page.screenshot(path=str(OUT/'native-success.png'));print('PASS native HTTP origin reload, browser close/reopen, partial interview, export/import, slot isolation and language change.')
 finally:ctx.close()

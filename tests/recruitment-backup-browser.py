"""Recruiting checkpoint backup survives a simulated quota failure and restores without overwriting a career."""
from pathlib import Path
import json, os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output/recruitment'));OUT.mkdir(parents=True,exist_ok=True)
HTML=(ROOT/'index.html').read_text(); KEY='fsim-living-wall-street-v1'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage']); page=b.new_page(accept_downloads=True,viewport={'width':1366,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.set_default_timeout(7000)
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},fail:false,getItem(k){return this.data[k]??null},setItem(k,v){if(this.fail)throw new DOMException('Quota exceeded','QuotaExceededError');this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 page.set_content(HTML,wait_until='domcontentloaded')
 def click(a,args=None):
  ok=page.evaluate('''([a,args])=>{let b=[...document.querySelectorAll('[data-action]')].find(e=>e.dataset.action===a&&!e.disabled&&(args===null||JSON.stringify(JSON.parse(e.dataset.args))===JSON.stringify(args)));if(!b)return false;b.click();return true;}''',[a,args]);assert ok,(a,args);assert not errors,errors
 def upload(raw,name):
  page.locator('#file').set_input_files({'name':name,'mimeType':'application/json','buffer':raw.encode()})
 def durable(k):return page.evaluate('(k)=>localStorage.getItem(k)',k)
 upload((ROOT/'tests'/'pe-legacy-v014.json').read_text(),'legacy-pe.json');page.wait_for_function('(k)=>localStorage.getItem(k)!==null',arg=KEY);career=durable(KEY);click('home');click('starter',['alpha']);page.locator('#seed').fill('2020');click('startQuick');click('submitApplications');assert page.locator('.question').count()==5
 # First choice persists normally; second choice is kept only in memory when quota is exhausted.
 page.locator('.question').nth(0).locator('button').nth(1).click();checkpoint1=durable(KEY+'-recruit-1');page.evaluate('localStorage.fail=true');page.locator('.question').nth(1).locator('button').nth(2).click();assert durable(KEY+'-recruit-1')==checkpoint1;assert page.locator('.notice.error').count()>=1
 with page.expect_download() as d:click('exportRecruit')
 d.value.save_as(str(OUT/'recruitment-backup.json'));backup=(OUT/'recruitment-backup.json').read_text();j=json.loads(backup);assert j['type']=='FSIM-recruitment' and j['schema']==1;assert any(a[:2]==[1,2] for a in j['data']['answers'].values());page.screenshot(path=str(OUT/'quota-export.png'))
 click('pauseRecruit');click('discardRecruit');page.evaluate('localStorage.fail=false');assert durable(KEY)==career
 upload(backup,'recruitment-backup.json');page.wait_for_selector('.question');assert durable(KEY)==career;restored=json.loads(durable(KEY+'-recruit-1'));assert restored==j['data'];assert page.locator('.notice.error').count()==0;page.screenshot(path=str(OUT/'restored-interview.png'))
 click('pauseRecruit');broken=json.loads(backup);broken['data']['checkpoint']['attempt']=-1;before=durable(KEY+'-recruit-1');upload(json.dumps(broken),'corrupt-recruitment.json');page.wait_for_selector('.notice.error');assert durable(KEY)==career;assert durable(KEY+'-recruit-1')==before;assert not errors,errors
 # Reimport the same valid backup into slot 2; slot 1 and its career remain byte-for-byte unchanged.
 click('selectSlot',[2]);upload(backup,'slot2-recruitment.json');page.wait_for_selector('.question');assert durable(KEY)==career;assert durable(KEY+'-recruit-1')==before;assert json.loads(durable(KEY+'-recruit-2'))==j['data'];assert durable(KEY+'-slot-2') is None
 print('PASS: export during quota failure, partial-answer recovery, invalid backup rejection, existing career preservation and independent slot import.');b.close()

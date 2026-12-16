from pathlib import Path
import os, json, re
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; OUT=Path(os.environ.get('FSIM_QA_OUT','/mnt/data/fsim-localized-QA'));OUT.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.set_default_timeout(5000)
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 def check(cond,msg):
  assert cond,msg
 def opt_disabled(id,value):return page.locator(f'#{id} option[value="{value}"]').evaluate('(e)=>e.disabled')
 def opts(id):return page.locator(f'#{id} option').evaluate_all('(es)=>es.map(e=>e.value)')
 def select(id,v):page.locator('#'+id).select_option(v)
 def click(id,args=None):
  check(page.evaluate('''([id,args])=>{let b=[...document.querySelectorAll('[data-action]')].find(e=>e.dataset.action===id&&!e.disabled&&(args===null||JSON.stringify(JSON.parse(e.dataset.args))===JSON.stringify(args)));if(!b)return false;b.click();return true;}''',[id,args]),(id,args));check(not errors,errors)
 for lang in ['zh','en']:
  check(page.locator('html').get_attribute('lang')==lang,'wrong language');check(opts('bg')==['college','mfe','msc','mba','phd'],'wrong degrees');check(opt_disabled('bg','mba'),'MBA unlocked with no work');select('prior','research');check(opts('years')==['1','2','3'],'year cap');select('years','2');check(opt_disabled('bg','mba'),'2-year MBA unlocked');select('years','3');check(not opt_disabled('bg','mba'),'3-year MBA locked');select('bg','mba');check(page.locator('#bg').input_value()=='mba','cannot select eligible MBA');page.screenshot(path=str(OUT/f'mba-eligible-{lang}.png'),full_page=True);(OUT/f'home-{lang}.txt').write_text(page.locator('body').inner_text());select('years','2');check(page.locator('#bg').input_value()!='mba' and opt_disabled('bg','mba'),'MBA not cleared after reduction');select('bg','phd');check(opts('master')==['','mfe','msc','mba'],'wrong prior degree');check(opt_disabled('master','mba'),'prior MBA unlocked');select('years','3');check(not opt_disabled('master','mba'),'prior MBA not unlocked');select('master','mba');select('prior','');check(page.locator('#master').input_value()=='','prior MBA not cleared');select('bg','college');page.screenshot(path=str(OUT/f'mba-locked-{lang}.png'),full_page=True);click('language')
 click('starter',['alpha']);page.locator('#seed').fill('209');click('startQuick');click('submitApplications');check(page.locator('.question').count()==5,'recruit questions');(OUT/'recruit-zh.txt').write_text(page.locator('body').inner_text());page.screenshot(path=str(OUT/'recruit-zh.png'),full_page=True);click('language');(OUT/'recruit-en.txt').write_text(page.locator('body').inner_text());check(not errors,errors);b.close();print('PASS: actual DOM; bilingual opening, 0–2 year locks, 3-year unlock, removal, PhD prior-MBA gating, and MFE recruiting.')

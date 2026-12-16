from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output'));OUT.mkdir(parents=True,exist_ok=True)
ROOT=Path(__file__).resolve().parents[1];html=(ROOT/'index.html').read_text();key='fsim-living-wall-street-v1';errors=[]
# Load a genuine legacy fixture through the same JSON import path as a player.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1366,'height':900},accept_downloads=True);page.set_default_timeout(6000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},fail:false,getItem(k){return this.data[k]??null},setItem(k,v){if(this.fail)throw new DOMException('Quota exceeded','QuotaExceededError');this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 page.set_content(html,wait_until='domcontentloaded')
 def click(a,args=None):
  loc=page.locator(f'[data-action="{a}"]:not([disabled])');arr=loc.evaluate_all('(els)=>els.map(x=>JSON.parse(x.dataset.args))');ix=next(i for i,x in enumerate(arr) if args is None or x==args);el=loc.nth(ix)
  if not el.is_visible():
   detail=el.locator('xpath=ancestor::details[contains(@class,"nav-group")]').first
   if detail.count():detail.locator('summary').click()
  el.click()
 # Use a genuine legacy fixture and select a different slot to check isolation.
 legacy=(ROOT/'tests'/'pe-legacy-v014.json').read_text();v=json.loads(legacy);assert v.get('q') is not None
 page.locator('#file').set_input_files({'name':'legacy-pe.json','mimeType':'application/json','buffer':legacy.encode()});page.wait_for_function(f'localStorage.getItem("{key}")!==null');before=page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))');assert page.evaluate(f'FSIM.inspectSave(JSON.parse(localStorage.getItem("{key}")))');print('Imported old PE career at Q',before['q'],flush=True)
 if before['ended']:click('extendCareer');before=page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 page.evaluate('localStorage.fail=true');click('quickQuarter');assert page.locator('.save-warning').count()==1;assert page.locator('.page .notice[role=alert]').count()==1;assert page.evaluate(f'JSON.parse(localStorage.getItem("{key}")).q')==before['q'];page.screenshot(path=str(OUT/'storage-warning.png'))
 click('home');click('resume');assert page.locator('.save-warning').count()==1
 with page.expect_download() as dl:click('saveExport')
 dl.value.save_as(str(OUT/'memory-recovered.json'));mem=json.loads((OUT/'memory-recovered.json').read_text());assert mem['q']==before['q']+1;print('Quota failure retains new quarter in memory and export, durable storage remains unchanged.',flush=True)
 page.evaluate('localStorage.fail=false');click('home');assert page.evaluate(f'JSON.parse(localStorage.getItem("{key}")).q')==mem['q'];click('resume');assert page.locator('.save-warning').count()==0;click('home');assert page.evaluate(f'JSON.parse(localStorage.getItem("{key}")).q')==mem['q'];click('selectSlot',[2]);page.evaluate(f'localStorage.setItem("{key}-slot-2","{{broken JSON")');click('language');assert page.locator('[data-action=exportRaw]').count()==1;page.screenshot(path=str(OUT/'damaged-slot.png'))
 with page.expect_download() as dl:click('exportRaw')
 dl.value.save_as(str(OUT/'damaged-recovery.json'));assert (OUT/'damaged-recovery.json').read_text()=='{broken JSON';assert page.evaluate(f'JSON.parse(localStorage.getItem("{key}")).q')==mem['q'];print('Damaged slot raw recovery, other slot unchanged.',flush=True)
 # Invalid imports must not overwrite even a corrupt slot.
 page.locator('#file').set_input_files({'name':'invalid.json','mimeType':'application/json','buffer':b'{"q":1}'});page.wait_for_selector('.notice.error');assert page.evaluate(f'localStorage.getItem("{key}-slot-2")')=='{broken JSON';assert not errors,errors
 print('PASS storage write failure, same-tab recovery, durable retry, legacy import, invalid import, raw corrupt-slot export and slot isolation.',flush=True);b.close()

"""Chromium UI test with injected page + simulated storage. This does not certify native storage."""
from pathlib import Path
import json,os,tempfile
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output/extras'));OUT.mkdir(parents=True,exist_ok=True)
KEY='fsim-living-wall-street-v1';PREFIX=KEY+'-extra-'; html=(ROOT/'index.html').read_text()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1366,'height':900},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},fail:false,getItem(k){return this.data[k]??null},setItem(k,v){if(this.fail)throw Error('simulated quota');this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})");page.set_content(html,wait_until='domcontentloaded');page.set_default_timeout(5000)
 def click(a,args=None,optional=False):
  ok=page.evaluate('''([a,args])=>{const el=[...document.querySelectorAll('[data-action]')].find(e=>e.dataset.action===a&&!e.disabled&&!e.hidden&&(args===null||JSON.stringify(JSON.parse(e.dataset.args))===JSON.stringify(args)));if(!el)return false;el.click();return true;}''',[a,args]);assert ok or optional,(a,args);assert not errors,errors;return ok
 def read(k):return page.evaluate('(k)=>localStorage.getItem(k)',k)
 def qstate(i=1):return json.loads(read(PREFIX+'quest-'+str(i)))
 def progress(i=1):return page.evaluate('q=>FSIMExtras.questProgress(q)',qstate(i))
 def setv(id,val):
  assert page.evaluate('''([id,val])=>{let e=document.getElementById(id);if(!e)return false;e.value=String(val);if(e.value!==String(val))return false;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));return true}''',[id,val]),(id,val);assert not errors,errors
 def shot(name):page.screenshot(path=str(OUT/(name+'.png')),full_page=False)
 def import_data(data,name='import.json'):
  f=OUT/name;f.write_text(json.dumps(data,ensure_ascii=False));page.locator('#file').set_input_files(str(f));page.wait_for_timeout(80);assert not errors,errors
 def settle():click('nav',['dashboard']);click('quickQuarter')
 def select_quest(q,diff='standard',slot=1):
  click('questSlot',[slot]);click('questCategory',['all']);click('questSelect',[q]);click('questDifficulty',[diff]);click('questStart')
 def seeded(q,diff='standard',seed=42,slot=1):
  click('questSlot',[slot]);data=page.evaluate('([q,diff,seed])=>FSIMExtras.createQuest(q,diff,seed,"browser:"+q+":"+diff)',[q,diff,seed]);import_data(data,'seed-'+q+'.json');assert qstate(slot)['id']==q
 def case_submit():
  click('nav',['desk']);v=page.locator('#servicePanel .service-value').evaluate_all('(es)=>es.map(e=>Number(e.dataset.value))');a=-v[0]*v[1]/100-v[2];setv('serviceValue',round(a,2));setv('serviceDecision',0 if a<=v[3] else 1);click('serviceSubmit')
 # All tutorial chapters; switching language retains the currently selected chapter.
 shot('home');click('tutorial');shot('tutorial-zh');click('tutorialNext');click('language');assert 'Recruiting and offers' in page.locator('.tutorial-chapter').inner_text();shot('tutorial-en');
 for i in range(9):click('tutorialNext')
 assert len(json.loads(read(PREFIX+'tutorial')))==10;click('language');
 # A real ordinary career state, imported using UI. Unlock an achievement BEFORE any career chapter ends.
 ordinary=page.evaluate("FSIM.newGame({seed:42,name:'Career control',route:'am',department:'multi',firm:'north',bg:'college',school:'lakeside',horizon:12,profile:{major:'finance',talents:{markets:3,risk:3,valuation:3}}})")
 import_data(ordinary,'ordinary-career.json');case_submit();settle();assert json.loads(read(KEY))['q']==1;assert 'first' in json.loads(read(PREFIX+'achievements'));assert read('fsim-career-collection-v1') is None;career=read(KEY);award=read(PREFIX+'achievements');click('achievements');assert '第一份专业成果' in page.locator('#root').inner_text();shot('achievement-career');click('extraClose');click('home');click('questOpen');shot('quest-lobby-zh');click('language');shot('quest-lobby-en');click('language');click('questCategory',['research']);prev=page.locator('.quest-choice.selected').get_attribute('data-args');click('questRandom');assert page.locator('.quest-choice.selected').get_attribute('data-args')!=prev
 # Actual new quest, save/resume, exported backup to another independent quest slot.
 select_quest('allocation','relaxed',1);case_submit();settle();before=read(PREFIX+'quest-1');assert qstate()['game']['q']==1;click('home');click('questResume');assert read(PREFIX+'quest-1')==before
 with page.expect_download() as dl:click('questExport')
 f=OUT/'quest-backup.json';dl.value.save_as(str(f));assert json.loads(f.read_text())==json.loads(before);click('home');click('questSlot',[2]);page.locator('#file').set_input_files(str(f));page.wait_for_timeout(80);assert read(PREFIX+'quest-2')==before;case_submit();settle();assert progress(2)['status']=='success';shot('quest-result');assert read(KEY)==career and read(PREFIX+'achievements')==award
 # Completed records survive deletion and duplicate completion imports do not duplicate medals.
 finished=qstate(2);click('home');click('questDelete');assert read(PREFIX+'quest-2') is None;assert len(json.loads(read(PREFIX+'quest-archive')))==1;import_data(finished,'finished-quest.json');assert len(json.loads(read(PREFIX+'quest-archive')))==1;click('home');click('questDelete');
 # Quest timeout, cannot extend or fast-forward past the fixed deadline.
 select_quest('audit','advanced',3);assert not page.locator('[data-action=quickYear]:visible').count();assert not page.locator('[data-action=extendCareer]:visible').count();
 for i in range(4):settle()
 assert progress(3)['status']=='expired';assert qstate(3)['game']['q']==4;shot('expired-quest');click('home');click('questSlot',[1]);
 # Representative non-case quests. Import legitimate deterministic presets, then use actual controls.
 seeded('quantResearch','standard');click('nav',['lab']);setv('lab-project',0);setv('lab-signal','value');click('submitQuantLab');settle();click('nav',['lab']);setv('lab-project',0);setv('lab-signal','momentum');click('submitQuantLab');assert progress()['status']=='success';shot('quant-quest');click('home');
 seeded('technique','standard');click('nav',['skills']);
 for i in range(4):click('practiceTechnique',['python'])
 settle();assert progress()['status']=='success';shot('technique-quest');click('home');
 # Credit reports must actually mature: do not treat a submitted report as completed.
 seeded('creditReview','relaxed');click('nav',['lab']);setv('lab-project',0);setv('lab-issuer','fjord');setv('lab-stance','overweight');click('submitBondLab');assert progress()['value']==0
 for i in range(4):settle()
 assert progress()['status']=='success';shot('credit-quest');click('home');
 # VC challenge requires real new investment, not only frozen deal model.
 seeded('vcInvest','relaxed');click('nav',['lab']);setv('lab-project',0);setv('lab-stake',5);setv('lab-issuer','orbit');click('submitDealLab');assert progress()['value']==0;labid=qstate()['game']['lab']['records'][-1]['id'];click('nav',['fundbook']);click('requestFund',['invest',labid]);settle();assert progress()['status']=='success';shot('vc-quest');click('home');
 # Storage failure + recovery through quest backup (same active tab retains the latest envelope).
 select_quest('allocation','standard',3);page.evaluate('localStorage.fail=true');case_submit();settle();assert page.locator('.save-warning').count();
 with page.expect_download() as dl:click('questExport')
 f=OUT/'quota-quest-backup.json';dl.value.save_as(str(f));assert json.loads(f.read_text())['game']['q']==1;page.evaluate('localStorage.fail=false');click('home');click('questResume');assert qstate(3)['game']['q']==1;click('home');click('questSlot',[2]);bad=json.loads(f.read_text());bad['difficulty']='invalid';old=read(PREFIX+'quest-2');import_data(bad,'bad-quest.json');assert read(PREFIX+'quest-2')==old;assert page.locator('.notice.error').count();assert read(KEY)==career and read(PREFIX+'achievements')==award
 # Mobile: actual layout in each language (simulated storage remains unchanged).
 page.set_viewport_size({'width':390,'height':844});click('extraClose');click('tutorial');shot('mobile-tutorial-zh');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');click('language');shot('mobile-tutorial-en');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');click('extraClose');click('questOpen');shot('mobile-quests-en');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');click('language');shot('mobile-quests-zh');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');click('achievements');shot('mobile-achievements');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');assert read(KEY)==career and read(PREFIX+'achievements')==award;assert not errors,errors;print('PASS: tutorial and language, career achievement before chapter end, 5 successful quests, expiry, quota, save-slot isolation, export/import, dedup, invalid backup, and mobile layout.');b.close()

"""Browser regression: real case play, catalog filtering, hidden reveal, old archive and quest isolation. Mocked storage."""
from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output/internet-achievements'));OUT.mkdir(parents=True,exist_ok=True)
KEY='fsim-living-wall-street-v1'; AK=KEY+'-extra-achievements'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True);page=b.new_page(viewport={'width':1366,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})");page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded');page.set_default_timeout(5000)
 def click(a,args=None):
  ok=page.evaluate('''([a,args])=>{const el=[...document.querySelectorAll('[data-action]')].find(e=>e.dataset.action===a&&!e.disabled&&(args===null||JSON.stringify(JSON.parse(e.dataset.args))===JSON.stringify(args)));if(!el)return false;el.click();return true;}''',[a,args]);assert ok,(a,args);assert not errors,errors
 def awards():return json.loads(page.evaluate('(k)=>localStorage.getItem(k)',AK) or '{}')
 def body():return page.locator('#root').inner_text()
 def shot(n):page.screenshot(path=str(OUT/(n+'.png')))
 def card_count():return page.locator('[data-award-id]').count()
 def restore(s,name):
  f=OUT/name;f.write_text(json.dumps(s,ensure_ascii=False));page.locator('#file').set_input_files(str(f));page.wait_for_timeout(100);assert not errors,errors
 def setv(id,val):assert page.evaluate('''([id,val])=>{let e=document.getElementById(id);if(!e)return false;e.value=String(val);if(e.value!==String(val))return false;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));return true}''',[id,val]),(id,val)
 def case_submit(wrong=False):
  click('nav',['desk']);v=page.locator('#servicePanel .service-value').evaluate_all('(es)=>es.map(e=>Number(e.dataset.value))');a=-v[0]*v[1]/100-v[2];decision=0 if a<=v[3] else 1;setv('serviceValue',round(a,2));setv('serviceDecision',1-decision if wrong else decision);click('serviceSubmit')
 def settle():click('nav',['dashboard']);click('quickQuarter')
 # Compatibility test using a legacy archived unlock (not a simulated playthrough).
 page.evaluate('([k])=>localStorage.setItem(k,JSON.stringify({meme_excel:{name:"Legacy Player",q:12,career:"legacy"}}))',[AK]);click('achievements');assert card_count()==24;assert '104' in body();click('awardGroup',['internet']);assert card_count()==24;shot('internet-zh');click('awardRarity',['legendary']);assert card_count()>0;assert '隐藏成就' in body();assert '剧情反转' not in body();assert '非量化岗位入职' not in body();shot('secret-zh');click('language');assert 'Hidden achievement' in body() and 'Plot Twist' not in body();shot('secret-en');click('language');click('awardRarity',['all']);click('awardPage',[1]);assert card_count()==16;click('awardGroup',['meme']);click('awardStatus',['earned']);assert 'Excel才是我的母语' in body();assert 'Legacy Player' in body();assert card_count()==1
 # Fixture archive reveal exercises presentation only; real unlock is tested below.
 page.evaluate('([k])=>{let a=JSON.parse(localStorage.getItem(k));a.net_plot_twist={name:"Reveal QA",q:40,career:"fixture"};localStorage.setItem(k,JSON.stringify(a));}',[AK]);click('awardGroup',['internet']);assert '剧情反转' in body();assert '非量化岗位入职' in body();shot('revealed-secret');click('extraClose')
 # Real gameplay: submit wrong judgement, settle, then pass 3 consecutive cases.
 s=page.evaluate("FSIM.newGame({seed:42,name:'Meme Player',route:'am',department:'multi',firm:'north',bg:'college',school:'lakeside',horizon:12,profile:{major:'finance',talents:{markets:3,risk:3,valuation:3}}})");restore(s,'ordinary-start.json');case_submit(True);assert 'net_task_failed' not in awards();settle();assert 'net_task_failed' in awards();assert 'net_skill_issue' not in awards()
 for i in range(3):case_submit();settle()
 assert 'net_gg' in awards() and 'meme_excel' in awards();click('achievements');click('awardGroup',['internet']);click('awardStatus',['earned']);assert '成功地失败了' in body() and '这把稳了' in body();shot('real-unlocks-zh');click('language');assert 'Task Failed Successfully' in body() and 'GG EZ' in body();shot('real-unlocks-en');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');shot('mobile-unlocks-en');click('language');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');shot('mobile-unlocks-zh');click('extraClose');click('home');before=awards();click('questOpen');click('questSlot',[1]);click('questCategory',['all']);click('questSelect',['allocation']);click('questDifficulty',['relaxed']);click('questStart');case_submit(True);settle();assert awards()==before;assert not errors,errors;print('PASS: real wrong-judgement and 3-quarter streak unlocks; legacy archive, secret masking/reveal, pagination and tier filters, Chinese/English mobile, quest isolation.');b.close()

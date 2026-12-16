from pathlib import Path
import json,os,sys,traceback,math
from playwright.sync_api import sync_playwright
OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output'));OUT.mkdir(parents=True,exist_ok=True)
html=Path(__file__).resolve().parents[1].joinpath('index.html').read_text();role=sys.argv[1] if len(sys.argv)>1 else 'alpha';key='fsim-living-wall-street-v1'
config={'multi':('harbor',88),'alpha':('axis',42),'ma':('meridian',19),'buyout':('granite',71),'vc':('horizonvc',108),'strategy':('stratagem',11),'audit':('verity',123)};firm,seed=config[role];trace=[];errors=[];clicks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True);page=b.new_page(viewport={'width':1366,'height':900},accept_downloads=True);page.set_default_timeout(6000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},fail:false,getItem(k){return this.data[k]??null},setItem(k,v){if(this.fail)throw new DOMException('Quota exceeded','QuotaExceededError');this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 page.set_content(html,wait_until='domcontentloaded')
 def read():return page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 def event(kind,**extra):
  trace.append({'kind':kind,**extra});print(kind,json.dumps(extra,ensure_ascii=False)[:500],flush=True);(OUT/f'{role}-trace.json').write_text(json.dumps({'events':trace,'errors':errors,'clicks':clicks},ensure_ascii=False,indent=2))
 def shot(name):page.screenshot(path=str(OUT/f'{role}-{name}.png'))
 def click(a,args=None,optional=False):
  global clicks
  loc=page.locator(f'[data-action="{a}"]:not([disabled])');arr=loc.evaluate_all('(els)=>els.map(x=>JSON.parse(x.dataset.args))');ix=next((i for i,x in enumerate(arr) if args is None or x==args),None)
  if ix is None:
   if optional:return False
   raise AssertionError(f'missing {a}, {args}: {arr}')
  el=loc.nth(ix)
  if not el.is_visible():
   detail=el.locator('xpath=ancestor::details[contains(@class,"nav-group")]').first
   if detail.count():detail.locator('summary').click()
  el.click();clicks+=1;return True
 def sel(id,val,optional=False):
  l=page.locator('#'+id)
  if not l.count() and optional:return False
  l.select_option(str(val));return True
 def nav(x):click('nav',[x]);assert not errors,errors
 def check():assert page.evaluate(f'FSIM.inspectSave(JSON.parse(localStorage.getItem("{key}")))');assert not errors,errors
 try:
  # A new player selects an editable profile, not a privileged engine-created career.
  click('starter',[role]);page.locator('#name').fill('Release '+role);page.locator('#seed').fill(str(seed));assert page.locator('[data-action=start]').is_enabled();assert page.locator('#department').input_value()==role;page.evaluate('window.scrollTo(0,0)');shot('home');click('startQuick')
  # Save a partial interview before answering the rest, then recover exactly via the main menu.
  attempt=0
  for attempt in range(1,21):
   if attempt>1:click('selectFirm',[firm])
   click('submitApplications');qs=page.locator('.question');assert qs.count()==5,(role,attempt,qs.count())
   # Test-fixture answer key; the control flow and decisions are made through the DOM.
   answers=page.evaluate('([seed,dep,firm,attempt])=>FSIM.entryQuestions({opts:{seed,department:dep},attempt},firm).map(q=>q[3])',[seed,role,firm,attempt]);
   qs.nth(0).locator('button').nth(answers[0]).click()
   if attempt==1:
    cp=page.evaluate(f'localStorage.getItem("{key}-recruit-1")');click('pauseRecruit');click('continueRecruit');assert cp==page.evaluate(f'localStorage.getItem("{key}-recruit-1")');event('interview-resumed',identical=True)
   for i,a in enumerate(answers[1:],1):page.locator('.question').nth(i).locator('button').nth(a).click()
   click('submitInterview');event('interview',attempt=attempt,offers=page.locator('.offer-card').count());shot('recruitment')
   if click('acceptEntry',[firm],optional=True):break
   click('retryRecruit')
  else:raise AssertionError('no offer after 20 rounds')
  check();assert page.evaluate(f'localStorage.getItem("{key}-recruit-1")===null');shot('dashboard-entry')
  for q in range(12):
   s=read();assert s['q']==q
   if role in ('vc','buyout'):
    nav('fundbook');f=page.evaluate(f'FSIM.fundInfo(JSON.parse(localStorage.getItem("{key}")))');did=False
    if f['cash']<5:did=click('requestFund',['call'],True)
    if not did and (f['cash']<5 or q%4==2):
     h=next((x for x in f['positions'] if q-x['start']>=6),None)
     if h:did=click('requestFund',['exit',h['id']],True)
    if role=='vc' and not did and f['cash']>=5 and s['ap']>=2:
     nav('lab');companies=read()['companies']['startups'];target=next((c['id'] for c in companies if c['status']=='private' and c['cash']>0 and not any(h['issuer']==c['id'] for h in f['positions'])),None)
     if target:
      sel('lab-issuer',target);sel('lab-stake','5');click('submitDealLab',optional=True);nav('fundbook');choices=page.locator('[data-action="requestFund"]:not([disabled])').evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))');a=next((x for x in choices if x[0] in ['invest','follow']),None)
      if a:click('requestFund',a);event('investment',q=q,proposal=a)
    if q in (0,6,11):shot('fund-Q'+str(q))
   if role in ('ma','buyout') and q%2==0:
    nav('projects');click('openProject',optional=True);choices=page.locator('[data-action="labOpen"]:not([disabled])').evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))');a=next((x for x in choices if x[0]=='deal'),None)
    if a:
     click('labOpen',a);sel('lab-multiple',8,True);sel('lab-leverage',3,True);sel('lab-growth',5,True);sel('lab-stake',5,True);ok=click('submitDealLab',optional=True);event('deal-model',q=q,submitted=ok)
   elif role=='alpha':
    nav('projects')
    if q==0:click('openProject',optional=True)
    choices=page.locator('[data-action="labOpen"]:not([disabled])').evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))');a=next((x for x in choices if x[0]=='quant'),None)
    if a:
     click('labOpen',a);sel('lab-rebalance','3',True);sel('lab-size','25',True);ok=click('submitQuantLab',optional=True);event('quant-model',q=q,submitted=ok)
   elif role=='multi' and q%3==0:
    nav('lab');sel('lab-issuer','fjord',True);sel('lab-maturity',5,True);sel('lab-rateShock',100,True);sel('lab-spreadShock',100,True);event('bond-model',q=q,submitted=click('submitBondLab',optional=True))
   elif role in ('strategy','audit'):
    nav('desk');panel=page.locator('#servicePanel')
    if panel.count() and page.locator('[data-action=serviceSubmit]:not([disabled])').count():
     heading=panel.locator('h2').inner_text();facts=panel.locator('.service-value').evaluate_all('(els)=>els.map(e=>Number(e.dataset.value))');
     if '收入截止' in heading:value=facts[1];decision=0 if value>=facts[2] else 1
     elif '应收账款' in heading:value=round(facts[0]-facts[1]-facts[2],2);decision=0 if value>=facts[3] else 1
     elif '内部控制' in heading:value=round(100*facts[1]/facts[0],2);decision=0 if value>facts[2] else 1
     elif '存货计价' in heading:value=round(max(0,facts[0]-(facts[1]-facts[2])),2);decision=0 if value>=facts[3] else 1
     elif '银行存款对账' in heading:value=round(abs(facts[0]+facts[1]-facts[2]-(facts[3]-facts[4])),2);decision=0 if value>=facts[5] else 1
     elif '新市场进入' in heading:value=round(facts[0]*facts[1]/100*facts[2]/100*facts[3]/1000,2);decision=0 if value>=facts[4] else 1
     elif '获客策略' in heading:value=round(facts[0]*facts[1]/100*facts[2]-facts[3],2);decision=0 if value>=facts[4] else 1
     elif '增量经营' in heading:value=round(facts[0]*(1-facts[1]/100)-facts[2],2);decision=0 if value>=facts[3] else 1
     elif '定价策略' in heading:value=round(facts[0]*(1-facts[4]/100)*(facts[1]*(1+facts[3]/100)-facts[2])-facts[0]*(facts[1]-facts[2]),2);decision=0 if value>0 else 1
     elif '产能投资' in heading:value=round(12*facts[3]/(facts[0]*(1-facts[1]/100)-facts[2]),2);decision=0 if value<=facts[4] else 1
     else:raise RuntimeError('Unrecognized case '+heading)
     if q==2:decision=2
     page.locator('#serviceValue').fill(str(value));sel('serviceDecision',decision);click('serviceSubmit');event('client-case',q=q,heading=heading,calculation=value,decision=decision)
    if role=='strategy' and read()['ap']>=2 and q%2==0:
     nav('clients');info=page.evaluate(f'FSIM.clientsInfo(JSON.parse(localStorage.getItem("{key}")))');a=next((a for a in info['accounts'] if a['state']=='active'),None) or next((a for a in info['accounts'] if a['state'] in ('prospect','lost')),None)
     if a:click('clientAction',[a['id'],'service' if a['state']=='active' else 'pitch'],True)
   nav('dashboard');click('setPlan',['sustainable' if q%3==2 else 'balanced']);click('quickQuarter');check();s=read();assert s['q']==q+1;event('quarter',q=s['q'],fatigue=s['wellbeing']['fatigue'],health=s['health'],rank=s['rank'],rep=s['rep'])
   if q==5:
    before=read();click('home');click('resume');assert before==read();event('resume',identical=True)
   if q in (3,7,11):shot('Q'+str(q+1))
  assert read()['ended'];nav('profile');shot('cv');final=read();(OUT/f'{role}-save.json').write_text(json.dumps(final,ensure_ascii=False,indent=2));nav('record');shot('awards');click('home');archive=page.evaluate("JSON.parse(localStorage.getItem('fsim-career-collection-v1'))");assert len(archive)==1 and archive[0]['q']==12;click('resume');page.set_viewport_size({'width':390,'height':844});shot('mobile');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');click('language');assert page.evaluate('document.documentElement.lang')=='en';assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');assert not errors,errors;event('finished',q=final['q'],cash=final['cash'],health=final['health'],fatigue=final['wellbeing']['fatigue'],rank=final['rank'],rep=final['rep'],lab_count=len(final['lab']['records']),projects=len(final['completed']),client_events=len(final['clients']['events']),fund_events=len((final['privateFunds']['active'] or {}).get('events',[])))
 except Exception as e:
  event('error',message=str(e),stack=traceback.format_exc());shot('error');raise
 finally:b.close()

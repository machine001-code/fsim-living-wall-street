from pathlib import Path
import json,os,sys
from playwright.sync_api import sync_playwright
OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output'));OUT.mkdir(parents=True,exist_ok=True)
html=Path(__file__).resolve().parents[1].joinpath('index.html').read_text()
role=sys.argv[1] if len(sys.argv)>1 else 'vc';dept='vc' if role=='vc' else 'strategy';route='pe' if role=='vc' else 'ib';firm='horizonvc' if role=='vc' else 'stratagem';seed=108 if role=='vc' else 11;key='fsim-living-wall-street-v1';errors=[];trace=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True);page=b.new_page(viewport={'width':1366,'height':900});page.set_default_timeout(6000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 # The sandbox blocks navigation to local and intercepted HTTPS URLs. Test real DOM operations with simulated storage.
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 page.set_content(html,wait_until='domcontentloaded')
 def read():return page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 def event(kind,**extra):
  trace.append({'kind':kind,**extra});print(kind,extra,flush=True);(OUT/f'{role}-browser-trace.json').write_text(json.dumps({'events':trace,'errors':errors},ensure_ascii=False,indent=2))
 def shot(name):page.screenshot(path=str(OUT/f'{role}-{name}.png'))
 def click(a,args=None,optional=False):
  loc=page.locator(f'[data-action="{a}"]:not([disabled])');arr=loc.evaluate_all('(els)=>els.map(x=>JSON.parse(x.dataset.args))');ix=next((i for i,x in enumerate(arr) if args is None or x==args),None)
  if ix is None:
   if optional:return False
   raise AssertionError(f'missing {a}, {args}: {arr}')
  el=loc.nth(ix)
  if not el.is_visible():
   detail=el.locator('xpath=ancestor::details[contains(@class,"nav-group")]').first
   if detail.count():detail.locator('summary').click()
  el.click();return True
 def select(id,val):page.locator('#'+id).select_option(str(val))
 def nav(x):click('nav',[x]);assert not errors,errors
 def check():assert page.evaluate(f'FSIM.inspectSave(JSON.parse(localStorage.getItem("{key}")))');assert not errors,errors
 page.locator('#name').fill('Jamie Lin' if role=='vc' else 'Morgan Lin');select('major','finance');select('school','lakeside');select('route',route);select('department',dept);select('firm',firm);select('prior',firm);select('priorDept',dept);select('years','2');select('intern1',firm);select('internDept1',dept);click('autoTalents');page.locator('#seed').fill(str(seed));click('start')
 for attempt in range(1,16):
  if attempt>1:click('selectFirm',[firm])
  click('submitApplications')
  qs=page.locator('.question');assert qs.count()==5,(role,attempt,qs.count())
  # Test fixture answer key only; every answer and submission is performed via visible controls.
  answers=page.evaluate('([seed,dep,firm,attempt])=>FSIM.entryQuestions({opts:{seed,department:dep},attempt},firm).map(q=>q[3])',[seed,dept,firm,attempt]);
  for i,a in enumerate(answers):qs.nth(i).locator('button').nth(a).click()
  click('submitInterview');event('interview',attempt=attempt,offers=page.locator('.offer-card').count());shot('recruitment')
  if click('acceptEntry',[firm],optional=True):break
  click('retryRecruit')
 else:raise AssertionError('no offer after 15 rounds')
 check();shot('dashboard-entry')
 for q in range(12):
  s=read();assert s['q']==q
  if role=='vc':
   nav('fundbook');f=page.evaluate(f'FSIM.fundInfo(JSON.parse(localStorage.getItem("{key}")))');did=False
   if f['cash']<5:did=click('requestFund',['call'],True)
   if not did and (f['cash']<5 or q%4==2):
    h=next((x for x in f['positions'] if q-x['start']>=6),None)
    if h:did=click('requestFund',['exit',h['id']],True)
   if not did and f['cash']>=5 and s['ap']>=2:
    nav('lab');companies=read()['companies']['startups'];target=next((c['id'] for c in companies if c['status']=='private' and c['cash']>0 and not any(h['issuer']==c['id'] for h in f['positions'])),None)
    if target:
     select('lab-issuer',target);select('lab-stake','5');click('submitDealLab',optional=True);nav('fundbook');loc=page.locator('[data-action="requestFund"]:not([disabled])');choices=loc.evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))');a=next((x for x in choices if x[0] in ['invest','follow']),None)
     if a:click('requestFund',a);event('investment',q=q,proposal=a)
   if q in (0,6,11):shot('fund-Q'+str(q))
  else:
   nav('clients');info=page.evaluate(f'FSIM.clientsInfo(JSON.parse(localStorage.getItem("{key}")))');a=next((a for a in info['accounts'] if a['state']=='active'),None) or next((a for a in info['accounts'] if a['state'] in ('prospect','lost')),None)
   if a:click('clientAction',[a['id'],'service' if a['state']=='active' else 'pitch'],True)
   if q in (0,6,11):shot('clients-Q'+str(q))
  nav('dashboard');click('setPlan',['sustainable' if q%3==2 else 'balanced']);click('quickQuarter');check();s=read();assert s['q']==q+1;event('quarter',q=s['q'],fatigue=s['wellbeing']['fatigue'],health=s['health'],rank=s['rank'])
  if q==5:
   before=read();click('home');click('resume');assert before==read();event('resume',identical=True)
 assert read()['ended'];nav('record');shot('awards');final=read();(OUT/f'{role}-final-save.json').write_text(json.dumps(final,ensure_ascii=False,indent=2));click('home');archive=page.evaluate("JSON.parse(localStorage.getItem('fsim-career-collection-v1'))");assert len(archive)==1 and archive[0]['q']==12;event('collection',archive=archive);click('resume');page.set_viewport_size({'width':390,'height':844});shot('mobile');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');assert not errors,errors;event('finished',q=final['q'],cash=final['cash'],health=final['health'],fatigue=final['wellbeing']['fatigue'],client_events=len(final['clients']['events']),fund_events=len((final['privateFunds']['active'] or {}).get('events',[])))
 b.close()

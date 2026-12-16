from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,json,os,traceback
OUT=Path(os.environ.get('FSIM_PLAYTEST_OUT',str(Path(__file__).resolve().parents[1]/'artifacts'/'playthrough'))); OUT.mkdir(exist_ok=True,parents=True)
version,role=sys.argv[1:3]; html=Path(sys.argv[3]).read_text(); label=version+'-'+role; key='fsim-living-wall-street-v1'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);page.set_default_timeout(4500);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})");page.set_content(html,wait_until='domcontentloaded')
 events=[];clicks=0
 def log(event,**kw):
  events.append({'event':event,**kw});print(event,json.dumps(kw,ensure_ascii=False),flush=True);(OUT/(label+'-trace.json')).write_text(json.dumps({'version':version,'role':role,'clicks':clicks,'errors':errors,'events':events},ensure_ascii=False,indent=2))
 def read():return page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 def click(a,args=None,n=0,optional=False):
  global clicks
  l=page.locator(f'[data-action="{a}"]:not([disabled])'); matches=[i for i,v in enumerate(l.evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))')) if v==args] if args is not None else [n] if l.count()>n else []
  if not matches:
   if optional:return False
   raise RuntimeError(f'Unavailable: {a} {args}')
  l=l.nth(matches[0]);txt=l.inner_text();l.click();clicks+=1;return txt or True
 def nav(a):click('nav',[a])
 def sel(id,v):page.locator('#'+id).select_option(v)
 def shot(n):page.screenshot(path=str(OUT/(label+'-'+n+'.png')))
 def brief(s):
  rows=[x for r in s['department']['history'] for x in r['results']];labs=s['lab']['records'];return dict(q=s['q'],rank=s['rank'],cash=s['cash'],health=s['health'],stress=s['stress'],rep=s['rep'],performance=s['performance'],trust=s['trust'],ap=s['ap'],completed=len(s['completed']),successes=sum(x['result']=='success' for x in s['completed']),tasks=len(rows),approved=sum(x['pass'] for x in rows),tech=s['growth']['techniques'],labs=len(labs),services=[{**x['serviceReview'],'title':x['service']['title']['en'],'value':x['service']['value'],'answer':x['service']['answer'],'q':r['q']} for r in s['department']['history'] for x in r['results'] if x.get('service')],last=s['last'])
 try:
  page.locator('#name').fill('Robin Chen' if role=='quant' else 'Casey Lin' if role=='audit' else 'Morgan Wu');sel('major','math' if role=='quant' else 'accounting' if role=='audit' else 'econ');sel('school','crown' if role=='quant' else 'lakeside')
  if role=='quant':
   sel('bg','mfe');sel('school','northbridge');sel('undergrad','crown');sel('route','quant');sel('department','alpha');sel('firm','axis');sel('intern1','axis');sel('internDept1','alpha')
  elif role=='audit':
   if not click('chooseIndustry',['ib','audit'],optional=True):sel('route','ib');sel('department','audit')
   sel('firm','verity');sel('intern1','verity');sel('internDept1','audit')
  else:
   if not click('chooseIndustry',['ib','strategy'],optional=True):sel('route','ib');sel('department','strategy')
   sel('firm','stratagem');sel('intern1','stratagem');sel('internDept1','strategy')
  click('autoTalents');page.locator('#seed').fill('42' if role=='quant' else '123');log('opening',preview=page.locator('.preview-stack').inner_text());click('start')
  for f in (['vector','kepler'] if role=='quant' else ['ledgerstone'] if role=='audit' else ['cairn']):click('selectFirm',[f],optional=True)
  click('submitApplications');qs=page.locator('.question');log('interview',text=qs.all_inner_texts());answers=[1,2,1,1] if role=='quant' else [1,0,1,1] if role=='audit' else [1,1,0,0]
  for i,a in enumerate(answers):
   if i<qs.count():qs.nth(i).locator('button').nth(a).click();clicks+=1
  click('submitInterview');log('offers',text=page.locator('.offer-card').all_inner_texts());shot('offers')
  if not click('acceptEntry',['axis' if role=='quant' else 'verity' if role=='audit' else 'stratagem'],optional=True):click('acceptEntry')
  log('entry',**brief(read()));shot('entry')
  for q in range(12):
   assert read()['q']==q
   if role=='quant' and (q in [0,4,8] if version=='old' else q==0 or any(p.get('detail',{}).get('requiresValidation') and not p.get('review') and not p.get('detail',{}).get('labId') for p in read()['projects'])):
    nav('projects');
    if q==0 or version=='old':click('openProject',optional=True);click('configureProject',optional=True)
    click('labOpen',optional=True)
    if page.locator('#lab-rebalance').count():
     page.locator('#lab-rebalance').select_option('3');page.locator('#lab-size').select_option('25');log('quant_preview',q=q,text=page.locator('.page').inner_text()[:2000]);click('submitQuantLab',optional=True);log('quant_frozen',q=q,records=read()['lab']['records'][-1:]);shot('lab-Q'+str(q))
   if role in ['audit','consulting']:
    nav('desk')
    if q==0 or q==4:log('desk',q=q,text=page.locator('.page').inner_text()[:5500]);shot('desk-Q'+str(q))
    if page.locator('[data-action=serviceSubmit]:not([disabled])').count():
     case=page.locator('#servicePanel');heading=case.locator('h2').inner_text();facts=case.locator('.service-value').evaluate_all('(els)=>els.map(e=>Number(e.dataset.value))');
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
     # Deliberately test one bad professional judgement in each service career; retain all other decisions.
     if q==2:decision=2
     page.locator('#serviceValue').fill(str(value));page.locator('#serviceDecision').select_option(str(decision));click('serviceSubmit');log('case_submitted',q=q,heading=heading,facts=facts,calculation=value,decision=decision)
     if q==0:shot('case-submitted')
    else:
     l=page.locator('[data-action=departmentWork]:not([disabled])'); rows=l.evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))'); deep=next((r for r in rows if r[1]=='deep'),None)
     if deep:click('departmentWork',deep)
   nav('dashboard');plan='sustainable' if read()['stress']>67 else ('expert' if q<2 else 'balanced');click('setPlan',[plan]);click('quickQuarter');s=read();assert s['q']==q+1;log('quarter',plan=plan,**brief(s))
   if s['q'] in [4,8,12]:shot('Q'+str(s['q']))
  nav('profile');shot('cv')
  with page.expect_download() as dl:click('saveExport')
  dl.value.save_as(str(OUT/(label+'-save.json')))
  log('finished',**brief(read()));assert not errors,errors
 except Exception as e:log('error',message=str(e),stack=traceback.format_exc());shot('error');raise
 finally:b.close()

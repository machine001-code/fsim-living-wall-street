from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,json,os,traceback
OUT=Path(os.environ.get('FSIM_QA_OUT','/mnt/data/fsim-v015-test')); OUT.mkdir(exist_ok=True,parents=True)
role=sys.argv[1]; key='fsim-living-wall-street-v1';html=Path(__file__).resolve().parents[1].joinpath('index.html').read_text()
config={'am':('am','multi','north',['atlas','harbor'],[1,1,1,0],88),'ib':('ib','ma','meridian',['cedar','sterling'],[1,0,0,0],19),'pe':('pe','buyout','granite',['oak','summit'],[1,0,0,0],71),'vc':('pe','vc','horizonvc',['sequoiafiction'],[1,0,2,1],108)}
route,dep,firm,others,answers,seed=config[role];events=[];clicks=0;errors=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True);page=b.new_page(viewport={'width':1366,'height':940},accept_downloads=True);page.set_default_timeout(6000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})");page.set_content(html,wait_until='domcontentloaded')
 def read():return page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 def log(event,**kw):
  events.append({'event':event,**kw});(OUT/(role+'-ui-trace.json')).write_text(json.dumps({'role':role,'clicks':clicks,'errors':errors,'events':events},ensure_ascii=False,indent=2));print(event,json.dumps(kw,ensure_ascii=False)[:1600],flush=True)
 def click(a,args=None,optional=False):
  global clicks
  l=page.locator(f'[data-action="{a}"]:not([disabled])'); arr=l.evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))');inds=[i for i,v in enumerate(arr) if args is None or v==args];
  if not inds:
   if optional:return False
   raise RuntimeError(f'Unavailable {a} {args}: {arr}')
  l.nth(inds[0]).click();clicks+=1;return True
 def nav(x):click('nav',[x])
 def sel(k,v,optional=False):
  l=page.locator('#'+k)
  if optional and not l.count():return False
  l.select_option(str(v));return True
 def shot(n):page.screenshot(path=str(OUT/(role+'-'+n+'.png')))
 def brief(s):
  rows=[x for r in s['department']['history'] for x in r['results']];labs=s['lab']['records'];return dict(q=s['q'],rank=s['rank'],rep=s['rep'],cash=s['cash'],health=s['health'],stress=s['stress'],trust=s['trust'],performance=s['performance'],projects=len(s['completed']),success=sum(x['result']=='success' for x in s['completed']),tasks=len(rows),passTasks=sum(x['pass'] for x in rows),holdings=len(s['holdings']),capital=s['fundCapital'],aum=s['mandate'],firmRevenue=s['firmRevenue'],labs=len(labs),last=s['last'],ended=s['ended'])
 def check():assert page.evaluate(f'FSIM.inspectSave(JSON.parse(localStorage.getItem("{key}")))');assert not errors,errors
 try:
  page.locator('#name').fill({'am':'Avery Zhou','ib':'Taylor Lin','pe':'Riley Chen','vc':'Jamie Wu'}[role]);sel('major','finance');sel('school','lakeside');sel('route',route);sel('department',dep);sel('firm',firm);sel('prior',firm);sel('priorDept',dep);sel('years','2');sel('intern1',firm);sel('internDept1',dep);click('chooseHorizon',[20]);click('autoTalents');page.locator('#seed').fill(str(seed));log('opening',preview=page.locator('.preview-stack').inner_text());click('start')
  for f in others:click('selectFirm',[f],optional=True)
  click('submitApplications');qs=page.locator('.question');log('interview',text=qs.all_inner_texts());assert qs.count()==4
  for i,a in enumerate(answers):qs.nth(i).locator('button').nth(a).click();clicks+=1
  click('submitInterview');log('offers',text=page.locator('.offer-card').all_inner_texts());shot('offers');assert click('acceptEntry',[firm],optional=True) or click('acceptEntry');check();log('entry',**brief(read()));shot('entry')
  for q in range(20):
   s=read();assert s['q']==q
   if role=='am':
    if q%4==0:
     nav('lab');sel('lab-issuer','fjord',True);sel('lab-maturity','5',True);sel('lab-rateShock','100',True);sel('lab-spreadShock','100',True);before=read()['ap'];ok=click('submitBondLab',optional=True);log('bond',q=q,submitted=ok,apBefore=before,apAfter=read()['ap']);
     if q==0:shot('bond')
    if q in [8,12,16]:
     nav('issuers');click('companyResearch',optional=True);click('publishView',optional=True);nav('securities');w=page.locator('#stockw0');auth=w.count() and w.is_enabled();
     if auth:w.fill('25');click('setStockWeights',optional=True)
     log('stock',q=q,authority=bool(auth),target=read()['professional']['book']['target']);shot('stock-Q'+str(q))
   elif role in ['ib','pe']:
    if q==0 or (q%2==0 and not any(not x.get('review') for x in read()['projects'])):
     nav('projects');click('openProject',optional=True);click('configureProject',optional=True)
    if q%2==0:
     nav('projects');
     # Attach to the first available active mandate; otherwise standalone research.
     loc=page.locator('[data-action="labOpen"]:not([disabled])');args=loc.evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))');deal=next((a for a in args if a[0]=='deal'),None)
     if deal:click('labOpen',deal);sel('lab-multiple','8',True);sel('lab-growth','5',True);sel('lab-leverage','3',True);sel('lab-stake','5',True);ok=click('submitDealLab',optional=True);log('deal',q=q,submitted=ok,project=deal[1]);
     else:log('deal',q=q,submitted=False,project=None)
     if deal and q in [0,8]:shot('deal-Q'+str(q))
   else:
    nav('fundbook'); f=page.evaluate(f'FSIM.fundInfo(JSON.parse(localStorage.getItem("{key}")))'); did=False
    if f['cash']<5:did=click('requestFund',['call'],optional=True)
    if not did and (f['cash']<5 or q%4==2):
     mature=next((x for x in f['positions'] if q-x['start']>=6),None)
     if mature:did=click('requestFund',['exit',mature['id']],optional=True)
    if not did and f['manager'] and q%4==1:did=click('fundDistribute',optional=True)
    if not did and f['cash']>=5:
     nav('lab'); target=next((i for i in ['orbit','mosaic'] if not any(h['issuer']==i for h in f['positions'])), 'orbit');sel('lab-issuer',target,True);sel('lab-stake','5',True);ok=click('submitDealLab',optional=True);log('venture-model',q=q,submitted=ok)
     nav('fundbook'); buttons=page.locator('[data-action="requestFund"]:not([disabled])').evaluate_all('(els)=>els.map(e=>JSON.parse(e.dataset.args))');a=next((x for x in buttons if x[0] in ['invest','follow']),None)
     if a:did=click('requestFund',a);log('committee',q=q,proposal=a)
    if q in [0,4,8,12,16,19]:shot('fund-Q'+str(q))
   nav('dashboard');plan='sustainable' if read()['stress']>67 else ('expert' if q<2 else 'balanced');click('setPlan',[plan]);click('quickQuarter');check();s=read();assert s['q']==q+1;log('quarter',plan=plan,**brief(s))
   if s['q'] in [4,12,20]:shot('Q'+str(s['q']))
   if q==9:
    before=read();click('home');click('resume');after=read();assert before==after;log('resume',q=after['q'],identical=True)
  nav('fundbook');shot('fund-final');f=page.evaluate(f'FSIM.fundInfo(JSON.parse(localStorage.getItem("{key}")))');log('fund-final',**{k:f[k] for k in ['kind','cash','nav','called','uncalled','distributed','tvpi','dpi','positions','events']});nav('profile');shot('cv');with_dl=page.expect_download()
  with with_dl as dl:click('saveExport')
  dl.value.save_as(str(OUT/(role+'-ui-save.json')));log('finished',**brief(read()));check();assert read()['ended']
 except Exception as e:log('error',message=str(e),stack=traceback.format_exc());shot('error');raise
 finally:b.close()

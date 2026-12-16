from pathlib import Path
import os,json,re,traceback
from playwright.sync_api import sync_playwright
OUT=Path(os.environ.get('FSIM_QA_OUT',str(Path(__file__).parent/'baseline')));OUT.mkdir(parents=True,exist_ok=True)
html=Path(os.environ.get('FSIM_HTML','/mnt/data/FSIM-Living-Wall-Street-1.0-Final.html')).read_text();key='fsim-living-wall-street-v1';trace=[];errors=[];clicks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],headless=True);page=b.new_page(viewport={'width':1366,'height':900},accept_downloads=True);page.set_default_timeout(5000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 page.set_content(html,wait_until='domcontentloaded')
 def read():return page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 def event(kind,**extra):
  trace.append({'kind':kind,**extra});print(kind,json.dumps(extra,ensure_ascii=False)[:2500],flush=True);(OUT/'trace.json').write_text(json.dumps({'events':trace,'errors':errors,'clicks':clicks},ensure_ascii=False,indent=2))
 def shot(name):page.screenshot(path=str(OUT/(name+'.png')))
 def choices(a):return page.locator(f'[data-action="{a}"]:not([disabled])').evaluate_all('(els)=>els.map(x=>JSON.parse(x.dataset.args))')
 def click(a,args=None,optional=False):
  global clicks
  loc=page.locator(f'[data-action="{a}"]:not([disabled])');arr=choices(a);ix=next((i for i,x in enumerate(arr) if args is None or x==args),None)
  if ix is None:
   if optional:return False
   raise AssertionError(f'missing {a}, {args}: {arr}')
  el=loc.nth(ix)
  if not el.is_visible():
   detail=el.locator('xpath=ancestor::details[contains(@class,"nav-group")]').first
   if detail.count():detail.locator('summary').click()
  el.click();clicks+=1;return True
 def sel(id,val):page.locator('#'+id).select_option(str(val))
 def nav(x):click('nav',[x]);assert not errors,errors
 def check():assert page.evaluate(f'FSIM.inspectSave(JSON.parse(localStorage.getItem("{key}")))');assert not errors,errors
 def summary(s):
  return {k:s.get(k) for k in ['q','rank','ap','cash','rep','performance','trust','health','stress','weights','mandate']}|{'fatigue':s['wellbeing']['fatigue'],'tech':{k:s['growth']['techniques'].get(k) for k in ['ratesCurve','creditModel','stressTest']},'completed':len(s['completed']),'strategies':len(s['strategies']),'last':s['last'],'benchmark':s['market']['benchmark'],'scope':s.get('mandateProfile')}
 try:
  click('starter',['alpha']);sel('route','am');sel('department','fixed');sel('intern1','silver');sel('internDept1','fixed');sel('firm','silver');page.locator('#name').fill('Taylor Shen');page.locator('#seed').fill('31729');assert page.locator('#bg').input_value()=='mfe';shot('home');click('startQuick')
  for attempt in range(1,9):
   for a in choices('selectFirm'):
    el=page.locator('[data-action=selectFirm]').filter(has_text='') # only add unselected
    if not any(json.loads(c.get_attribute('data-args'))==a for c in page.locator('.firm-choice[aria-pressed=true]').all()):click('selectFirm',a)
   click('submitApplications');qs=page.locator('.question');event('questions',round=attempt,questions=qs.all_inner_texts());
   for i in range(qs.count()):
    q=qs.nth(i);txt=q.locator('b').inner_text();opts=q.locator('button').all_inner_texts()
    # Visible question content, not engine's answer keys.
    rules=[('小幅收益率','修正久期'),('风险溢价','承担风险'),('收益率上升1个百分点','−5%'),('名义债券收益率上升','下降'),('实际回款不变','应收账款与收入确认'),('利率上升','下降'),('贴现率','下降'),('久期','修正久期'),('现金流','现金流'),('组合','风险')]
    # Match precise answers once observed. 
    ans=None
    for question,option in rules:
     if question in txt:
      m=next((x for x in opts if option in x),None)
      if m is not None:ans=m;break
    if ans is None and '近似实际收益率' in txt:
     v=re.findall(r'(\d+) bp',txt);ans=str(int(v[0])-int(v[1]))
    if ans is None:
     event('unrecognized',question=txt,options=opts);raise RuntimeError('Need review visible questions')
    event('answer',question=txt,answer=ans);q.locator('button').nth(opts.index(ans)).click();clicks+=1
   click('submitInterview');event('offers',round=attempt,text=page.locator('.recruit-layout').inner_text()[-5000:]);shot('offers-'+str(attempt))
   if click('acceptEntry',['silver'],True):break
   click('retryRecruit')
  else:raise RuntimeError('No Silverline offer')
  check();event('entry',state=summary(read()));shot('entry');(OUT/'entry-save.json').write_text(json.dumps(read(),ensure_ascii=False,indent=2))
  for q in range(12):
   s=read();assert s['q']==q;nav('projects');
   if not s['projects']:click('openProject',['credit' if q%2==0 else 'macro'],True)
   s=read();p=next((p for p in s['projects'] if not p['detail'].get('labId') and not p['review']),None)
   if p and click('labOpen',['bond',p['id']],True):
    # Compare rate/spread sensitivity at 2, 5, 10 years; select intermediate tenor and severe stress.
    scenarios=[]
    for term in [2,5,10]:
     sel('lab-maturity',term);sel('lab-rateShock',100)
     if page.locator('#lab-spreadShock').count():sel('lab-spreadShock',100)
     scenarios.append({'term':term,'metrics':page.locator('.lab-metrics').first.inner_text(),'stress':page.locator('.lab-scenario').inner_text()})
    sel('lab-maturity',5)
    if page.locator('#lab-stance').count():
     text=page.locator('.lab-metrics').first.inner_text();spread=float(re.search(r'信用利差\s+([\d.]+) bps',text)[1]);stance='overweight' if spread>=100 else 'neutral' if spread>=85 else 'underweight';sel('lab-stance',stance);event('relative-value-choice',q=q,spread_bps=spread,stance=stance)
    if click('submitBondLab',optional=True):event('bond-study',q=q,scenarios=scenarios,record=read()['lab']['records'][-1]);shot('bond-Q'+str(q))
   nav('dashboard');s=read();plan='sustainable' if s['wellbeing']['fatigue']>=22 or s['stress']>=62 else 'balanced';click('setPlan',[plan]);click('quickQuarter');check();s=read();assert s['q']==q+1;event('quarter',state=summary(s),plan=plan)
   if q==5:
    old=read();click('home');click('resume');assert old==read();event('resume',identical=True)
   if q in (3,7,11):shot('Q'+str(q+1))
  assert read()['ended'];(OUT/'final-save.json').write_text(json.dumps(read(),ensure_ascii=False,indent=2));nav('profile');shot('cv');nav('lab');shot('archive');nav('market');shot('market');
  if page.locator('.research-mandate').count():page.locator('.research-mandate').screenshot(path=str(OUT/'reference-mandate.png'));assert not choices('allocation');assert not choices('rebalance')
  event('finish',state=summary(read()),reports=read()['lab']['records'])
 except Exception as e:event('error',message=str(e),stack=traceback.format_exc());shot('error');raise
 finally:b.close()

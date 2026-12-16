from pathlib import Path
import json,re,traceback
from playwright.sync_api import sync_playwright
OUT=Path(__import__('os').environ.get('FSIM_QA_OUT','qa-output/mfe'));OUT.mkdir(parents=True,exist_ok=True);html=(Path(__import__('os').environ.get('FSIM_HTML', str(Path(__file__).resolve().parents[1]/'index.html')))).read_text();key='fsim-living-wall-street-v1';seed=2020;trace=[];errors=[];clicks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1440,'height':960},accept_downloads=True);page.set_default_timeout(5000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})")
 page.set_content(html,wait_until='domcontentloaded')
 def read():return page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 def event(kind,**extra):
  trace.append({'kind':kind,**extra});print(kind,json.dumps(extra,ensure_ascii=False)[:2400],flush=True);(OUT/'trace.json').write_text(json.dumps({'events':trace,'errors':errors,'clicks':clicks},ensure_ascii=False,indent=2))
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
 def summary(s):return {k:s.get(k) for k in ['q','rank','ap','cash','rep','performance','trust','health','stress','skills','salary']}|{'fatigue':s['wellbeing']['fatigue'],'tech':s['growth']['techniques'],'knowledge':len(s['knowledge']),'projects':[(p['id'],p['type'],p['stage'],p['progress'],p['quality']) for p in s['projects']], 'completed':len(s['completed']),'strategies':len(s['strategies'])}
 try:
  click('starter',['alpha']);page.locator('#name').fill('Alex Lin');page.locator('#seed').fill(str(seed));assert page.locator('#bg').input_value()=='mfe';assert page.locator('#department').input_value()=='alpha';page.evaluate('window.scrollTo(0,0)');shot('01-home');click('startQuick')
  for attempt in range(1,9):
   cards=page.locator('.firm-choice').all();options=[{'id':json.loads(c.get_attribute('data-args'))[0],'text':c.inner_text()} for c in cards];event('application-options',round=attempt,options=options)
   ranked=[]
   for o in options:
    m=re.search(r'简历匹配 / 门槛\s*(\d+)\s*/\s*(\d+)',o['text']);ranked.append((int(m[1])-int(m[2]) if m else 0,o['id']))
   for _,f in sorted(ranked,reverse=True):
    if page.locator('.firm-choice[aria-pressed=true]').count()>=3:break
    c=page.locator('.firm-choice').filter(has=page.locator('b')).all() # choose unselected from DOM args
    if [f] in choices('selectFirm') and not any(json.loads(el.get_attribute('data-args'))==[f] for el in page.locator('.firm-choice[aria-pressed=true]').all()):click('selectFirm',[f])
   click('submitApplications');qs=page.locator('.question');assert qs.count()==5,qs.count()
   for i in range(5):
    q=qs.nth(i);txt=q.locator('b').inner_text();opts=q.locator('button').all_inner_texts()
    concepts=[('财报公布前','前视偏差'),('相关系数为0.95','共同风险'),('比较500个模型','多重检验'),('价差不具平稳性','重新筛选'),('Delta中性','Gamma'),('高度相关的解释变量','降低方差'),('低流动性盘口','非线性市场冲击'),('久期中性的曲线交易','金额久期')]
    matched=next((y for x,y in concepts if x in txt),None)
    if matched:ans=next(x for x in opts if matched in x)
    elif '成交换手率200%' in txt:
     a,turn,cost=map(float,re.findall(r'(\d+(?:\.\d+)?)\s*%',txt));v=a-turn/100*cost;ans=min(opts,key=lambda x:abs(float(x.strip())-v))
    elif '修正久期' in txt and '收益率上升' in txt:
     a,bp=map(float,re.findall(r'\d+(?:\.\d+)?',txt));v=-a*bp/100;ans=min(opts,key=lambda x:abs(float(x.strip())-v))
    elif '年化算术均值' in txt:
     a,vol,*_=map(float,re.findall(r'\d+(?:\.\d+)?',txt));v=a/(12**.5*vol);ans=min(opts,key=lambda x:abs(float(x.strip())-v))
    else:raise RuntimeError('unknown '+txt+' / '+str(opts))
    event('answer',question=txt,answer=ans);q.locator('button').nth(opts.index(ans)).click();clicks+=1
    if attempt==1 and i==1:
     old=page.evaluate(f'localStorage.getItem("{key}-recruit-1")');click('pauseRecruit');click('continueRecruit');assert old==page.evaluate(f'localStorage.getItem("{key}-recruit-1")');event('interview-resume',identical=True)
   click('submitInterview');offers=page.locator('.offer-card');event('offers',round=attempt,results=page.locator('.recruit-layout').inner_text()[-6500:]);shot('02-offers-'+str(attempt))
   if offers.count():
    candidates=[]
    for o in offers.all():
     txt=o.inner_text();f=json.loads(o.locator('[data-action=acceptEntry]').get_attribute('data-args'))[0];sal=re.search(r'\$([\d,.]+)\s*/',txt);v=float(sal[1].replace(',','')) if sal else 0;load=2 if '工作压力 较高' in txt else 0 if '工作压力 较低' in txt else 1;candidates.append((load,-v,f,txt))
    c=sorted(candidates)[0];event('accepted',firm=c[2],offer=c[3]);click('acceptEntry',[c[2]]);break
   click('retryRecruit')
  else:raise RuntimeError('no offer')
  check();s=read();event('entry',state=summary(s),profile=s['profile']);shot('03-entry');(OUT/'entry-save.json').write_text(json.dumps(s,ensure_ascii=False,indent=2))
  signals=['value','momentum','quality','lowvol','pairs','curveCarry','volatility','optimized','ml','stat'];desired=['value','momentum','quality','curveCarry','ml','momentum','pairs','lowvol','volatility','optimized','stat'];opened=0;weight_changed=False;revision_started=False
  for q in range(12):
   s=read();assert s['q']==q;nav('projects');active=[p for p in s['projects'] if not p.get('review')]
   if q>=4 and not weight_changed and s['strategies'] and not s['quantBook']['pending'] and s['ap']>=2:
    w=page.locator('.quant-weight').first
    if w.count() and w.is_enabled():
     value=max(0,int(w.input_value())-10);w.fill(str(value));click('quantWeights');event('weight-request',q=q,new_weight=value,pending=read()['quantBook']['pending']);weight_changed=True
   s=read();active=[p for p in s['projects'] if not p.get('review')]
   if not active:
    pool=[a for a in choices('openProject') if a[0] in signals];target=desired[min(opened,len(desired)-1)]
    if not revision_started and q>=7 and choices('reviseQuant'):
     prev=choices('reviseQuant')[0];click('reviseQuant',prev);event('revision',q=q,prior=prev,project=read()['projects'][-1]['type']);revision_started=True
    elif pool:
     choice=next((a for a in pool if a[0]==target),pool[0]);click('openProject',choice);opened+=1;event('opened',q=q,project=choice[0])
   s=read();pending=next((p for p in s['projects'] if p['type'] in signals and not p.get('review') and not p['detail'].get('labId')),None)
   if pending:
    pid=pending['id'];click('configureProject',[pid,'liquid'],True)
    if click('labOpen',['quant',pid],True):
     trials=[]
     for size,freq,construction,execution,capacity in [(25,3,'equal','balanced',30),(33,3,'inverse','patient',30),(25,1,'sector','balanced',10)]:
      for field,val in [('size',size),('rebalance',freq),('construction',construction),('execution',execution),('capacity',capacity)]:
       if page.locator('#lab-'+field).count():sel('lab-'+field,val)
      metrics=page.locator('.lab-metrics').first.locator('.metric').all_inner_texts()
      def metric(k):return float(re.findall(r'[-+]?\d+(?:\.\d+)?',next(v for v in metrics if k in v).replace('−','-'))[-1])
      trials.append({'size':size,'freq':freq,'construction':construction,'execution':execution,'capacity':capacity,'annual':metric('年化收益'),'sharpe':metric('Sharpe'),'drawdown':metric('最大回撤'),'cost':metric('累计成本')})
     best=max(trials,key=lambda v:v['sharpe']-.02*v['drawdown']-.015*v['cost'])
     for field,val in [('size',best['size']),('rebalance',best['freq']),('construction',best['construction']),('execution',best['execution']),('capacity',best['capacity'])]:
      if page.locator('#lab-'+field).count():sel('lab-'+field,val)
     if q==0:shot('04-development-preview')
     if click('submitQuantLab',optional=True):
      r=read()['lab']['records'][-1];event('frozen',q=q,signal=r['params']['signal'],universe=r['params']['universe'],params=r['params'],trials=trials,chosen=best,test=r['test'],stress=r['stress']['return'],passed=r['pass']);shot('validation-Q'+str(q))
   nav('projects');s=read()
   if s['ap']>=4:
    a=next((a for a in choices('specialistWork') if a[1]=='rigor'),None)
    if a:click('specialistWork',a);event('specialist',q=q,args=a)
   s=read();nav('dashboard');plan='sustainable' if s['wellbeing']['fatigue']>=18 or s['stress']>=66 else 'balanced';click('setPlan',[plan]);click('quickQuarter');check();s=read();event('quarter',plan=plan,state=summary(s));assert s['q']==q+1
   if q in (3,7,11):shot('Q'+str(q+1))
   if q==5:
    old=read();click('home');click('resume');assert old==read();event('career-resume',identical=True)
  s=read();assert s['ended'];(OUT/'final-save.json').write_text(json.dumps(s,ensure_ascii=False,indent=2));nav('profile');shot('06-final-cv');nav('dashboard');shot('07-final-dashboard');nav('lab');shot('08-research-archive');nav('skills');shot('09-final-skills');event('finish',state=summary(s),valid=True)
 except Exception as e:
  event('error',message=str(e),stack=traceback.format_exc());shot('error');raise
 finally:b.close()

from pathlib import Path
import os,json,sys,traceback,time
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1];OUT=Path(os.environ.get('FSIM_QA_OUT','qa-output/roles'));OUT.mkdir(parents=True,exist_ok=True)
html=(ROOT/'index.html').read_text();KEY='fsim-living-wall-street-v1';requested=sys.argv[1:]
# Separate formulas based on visible case facts, not on FSIM's stored answers. Only interviews use test keys.
maths={
'multi':(lambda v:-v[0]*v[1]/100-v[2],lambda x,v:x<=v[3]),'equity':(lambda v:(v[0]*v[1]/100-v[2])*(1-v[3]/100)/v[4],lambda x,v:x>=v[5]),'fixed':(lambda v:v[0]*(1-v[3]/100)/v[1],lambda x,v:x>=v[2]),'amrisk':(lambda v:v[0]*(1-v[1]/100)-v[2],lambda x,v:x>=v[3]),'client':(lambda v:v[0]*(v[1]-v[2])/100,lambda x,v:x>=v[3]),'fundops':(lambda v:(v[0]+v[1]-v[2])/v[3],lambda x,v:abs(x-v[4])<=v[5]+1e-8),
'alpha':(lambda v:v[0]-v[1]*v[2]/10000,lambda x,v:x>=v[3]),'qtrade':(lambda v:(v[1]+v[2]-v[0])/v[0]*10000,lambda x,v:x<=v[3]),'qdev':(lambda v:sum(v[:3]),lambda x,v:x<=v[3]),'modelrisk':(lambda v:v[0]-v[1]*v[2],lambda x,v:x>=v[3]),'qdata':(lambda v:100*v[1]/v[0],lambda x,v:x<=v[2]),'qops':(lambda v:abs(v[0]*v[1]+v[2]-v[3]),lambda x,v:x<=v[4]),
'ma':(lambda v:v[0]-v[1]+v[2],lambda x,v:x<=v[3]),'ecm':(lambda v:100*v[1]/(v[0]+v[1]),lambda x,v:x<=v[2]),'dcm':(lambda v:v[0]*(v[1]-v[2])/100,lambda x,v:x>=v[3]),'rx':(lambda v:v[0]+v[1]-v[2]-v[3],lambda x,v:x>=v[4]),'coverage':(lambda v:max(0,v[0]+v[3]-v[1]-v[2]),lambda x,v:x<=0),'ibcontrol':(lambda v:v[0]-v[1],lambda x,v:x<=v[2]),'buyout':(lambda v:v[0]/(v[1]*(1-v[2]/100)),lambda x,v:x<=v[3]),'growth':(lambda v:v[0]*v[1]/100*v[2]/v[3],lambda x,v:x>=v[4]),'infra':(lambda v:v[0]/(v[1]+v[2]),lambda x,v:x>=v[3]),'valuecreation':(lambda v:v[0]/365*(v[1]-v[2]),lambda x,v:x>=v[3]),'peir':(lambda v:v[0]+v[1]*v[2]/100,lambda x,v:x>=v[3]),'pecontrol':(lambda v:abs(v[0]*v[1]/100-v[2]),lambda x,v:x<=v[3]),'vc':(lambda v:v[0]/v[1],lambda x,v:x>=v[2])}
def case_answer(role,heading,v):
 if role in maths:
  f,g=maths[role];value=round(f(v),2);return value,0 if g(value,v) else 1
 if '收入截止' in heading:value=v[1];decision=0 if value>=v[2] else 1
 elif '应收账款' in heading:value=round(v[0]-v[1]-v[2],2);decision=0 if value>=v[3] else 1
 elif '内部控制' in heading:value=round(100*v[1]/v[0],2);decision=0 if value>v[2] else 1
 elif '存货计价' in heading:value=round(max(0,v[0]-(v[1]-v[2])),2);decision=0 if value>=v[3] else 1
 elif '银行存款对账' in heading:value=round(abs(v[0]+v[1]-v[2]-(v[3]-v[4])),2);decision=0 if value>=v[5] else 1
 elif '新市场进入' in heading:value=round(v[0]*v[1]/100*v[2]/100*v[3]/1000,2);decision=0 if value>=v[4] else 1
 elif '获客策略' in heading:value=round(v[0]*v[1]/100*v[2]-v[3],2);decision=0 if value>=v[4] else 1
 elif '增量经营' in heading:value=round(v[0]*(1-v[1]/100)-v[2],2);decision=0 if value>=v[3] else 1
 elif '定价策略' in heading:value=round(v[0]*(1-v[4]/100)*(v[1]*(1+v[3]/100)-v[2])-v[0]*(v[1]-v[2]),2);decision=0 if value>0 else 1
 elif '产能投资' in heading:value=round(12*v[3]/(v[0]*(1-v[1]/100)-v[2]),2);decision=0 if value<=v[4] else 1
 else:raise AssertionError(heading)
 return value,decision
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 meta=b.new_page();meta.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})");meta.set_content(html,wait_until='domcontentloaded');roles=meta.evaluate('Object.values(FSIM.departments).map(d=>({id:d.id,route:d.route,firm:FSIM.firms.find(f=>FSIM.firmDepartments[f.id].includes(d.id)).id}))');meta.close()
 for d in roles:
  role=d['id'];firm=d['firm'];route=d['route'];seed=42
  if requested and role not in requested:continue
  page=b.new_page(viewport={'width':1366,'height':900});page.set_default_timeout(5000);errors=[];trace=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda e:e.accept())
  page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)},removeItem(k){delete this.data[k]}}})");page.set_content(html,wait_until='domcontentloaded')
  def click(a,args=None,optional=False):
   result=page.evaluate('''([a,args])=>{const el=[...document.querySelectorAll('[data-action]')].find(e=>e.dataset.action===a&&!e.disabled&&(args===null||JSON.stringify(JSON.parse(e.dataset.args))===JSON.stringify(args)));if(!el)return false;el.click();return true;}''',[a,args]);assert result or optional,(role,a,args);assert not errors,errors;return result
  def setv(id,val,required=True):
   r=page.evaluate('''([id,val])=>{let e=document.getElementById(id);if(!e)return false;e.value=String(val);if(e.value!==String(val))return false;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));return true}''',[id,val]);assert r or not required,(role,id,val);assert not errors,errors
  def read():return page.evaluate(f'JSON.parse(localStorage.getItem("{KEY}"))')
  def check():assert page.evaluate(f'FSIM.inspectSave(JSON.parse(localStorage.getItem("{KEY}")))');assert not errors,errors
  def shot(name):page.screenshot(path=str(OUT/f'{role}-{name}.png'),full_page=False)
  try:
   click('starter',[{'am':'multi','quant':'alpha','ib':'ma','pe':'buyout'}[route] if role not in ['vc','strategy','audit'] else role]);
   setv('department',role);setv('firm',firm);setv('intern1','');setv('intern2','');setv('prior',firm);setv('priorDept',role);setv('years','2');
   click('resetTalents')
   setv('major','physics' if route=='quant' else 'econ');setv('bg','phd' if route=='quant' else 'msc');setv('graduateSubject','physics' if route=='quant' else 'finance');setv('school','metropolitan');setv('undergrad','metropolitan');
   for k,v in {'quant':2,'valuation':2,'risk':2,'communication':2,'deal':1}.items():
    for _ in range(v):click('talent',[k,1],True)
   setv('name','Role review '+role);setv('seed',seed);assert page.locator('[data-action=startQuick]').is_enabled();click('startQuick');
   for attempt in range(1,21):
    if attempt>1:click('selectFirm',[firm]);
    click('submitApplications');qs=page.locator('.question');
    if qs.count():
     # Explicitly test-fixture interview key, not claimed human interview performance.
     answers=page.evaluate('([key,firm])=>FSIM.entryQuestions(FSIM.restoreRecruitment(JSON.parse(localStorage.getItem(key+"-recruit-1")).checkpoint),firm).map(q=>q[3])',[KEY,firm]);assert qs.count()==len(answers)
     for i,a in enumerate(answers):page.evaluate('([i,a])=>document.querySelectorAll(".question")[i].querySelectorAll("button")[a].click()',[i,a])
     click('submitInterview')
    if click('acceptEntry',[firm],True):break
    click('retryRecruit')
   else:raise AssertionError('No offers after 20 rounds')
   check();assert read()['department']['id']==role;shot('entry');click('nav',['desk']);shot('case-entry')
   for q in range(12):
    assert read()['q']==q;click('nav',['desk']);case=page.locator('#servicePanel');assert case.count();h=case.locator('h2').inner_text();v=case.locator('.service-value').evaluate_all('(els)=>els.map(e=>Number(e.dataset.value))');ans,dec=case_answer(role,h,v);setv('serviceValue',ans);setv('serviceDecision',2 if q==3 else dec);assert click('serviceSubmit');
    # Case goes through real submit action and normal quarter plan, not direct state manipulation.
    assert len(read()['department']['pending'])==1;click('nav',['dashboard']);click('setPlan',['sustainable' if q%3==2 else 'balanced']);click('quickQuarter');check();state=read();assert state['q']==q+1;result=next(x for x in state['department']['history'][-1]['results'] if x.get('service'));assert result['pass']==(q!=3),(h,ans,dec,result);trace.append({'q':q+1,'case':h,'value':ans,'decision':2 if q==3 else dec,'pass':result['pass'],'rank':state['rank'],'cash':state['cash']})
    if q==5:
     old=read();click('home');click('resume');assert old==read();check();
    if q==3:click('nav',['desk']);shot('failed-review')
   final=read();assert final['ended'];click('nav',['profile']);shot('cv');assert not errors,errors;(OUT/f'{role}-save.json').write_text(json.dumps(final,ensure_ascii=False));status='pass';detail={'q':final['q'],'rank':final['rank'],'cash':final['cash'],'rep':final['rep'],'attempt':attempt,'resumed':True}
  except Exception as e:
   status='fail';detail={'error':str(e),'stack':traceback.format_exc()};shot('error')
  finally:
   (OUT/f'{role}-trace.json').write_text(json.dumps({'role':role,'status':status,'detail':detail,'trace':trace,'pageerrors':errors},ensure_ascii=False,indent=2));print(role,status,detail,flush=True);page.close()
 b.close()

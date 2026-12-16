from playwright.sync_api import sync_playwright
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import json, os
ROOT=Path(__file__).resolve().parents[1]
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());
 url=f'http://127.0.0.1:{server.server_address[1]}/'
 injected=os.environ.get('FSIM_INJECTED')=='1'
 if injected:
  page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
  page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 else:page.goto(url,wait_until='domcontentloaded')
 assert page.get_by_role('button',name='一年挑战',exact=False).count()==0
 page.locator('#route').select_option('quant');page.locator('#bg').select_option('phd');page.locator('#school').select_option('northbridge');page.locator('#undergrad').select_option('crown');page.locator('#major').select_option('math');page.locator('#master').select_option('mfe');page.locator('#masterSchool').select_option('granite');page.locator('#prior').select_option('axis');page.locator('#years').select_option('3');page.locator('#intern1').select_option('axis');page.locator('#intern2').select_option('vector');
 assert page.get_by_text('0 / 20',exact=True).is_visible();assert page.get_by_role('button',name='进入招聘市场 →').is_enabled()
 page.locator('#years').select_option('2');page.get_by_role('button',name='按职业自动分配').click();assert page.get_by_text('0 / 20',exact=True).is_visible();page.locator('#years').select_option('3');assert page.get_by_role('button',name='进入招聘市场 →').is_disabled();page.locator('#years').select_option('2');page.locator('#firm').select_option('axis');page.locator('#name').fill('Test Scholar');page.locator('#seed').fill('42');
 if os.environ.get('FSIM_SCREENSHOTS'):
  page.evaluate('window.scrollTo(0,0)');page.screenshot(path='/mnt/data/fsim-v04-home.png',full_page=True)
 page.get_by_role('button',name='进入招聘市场 →').click();assert page.get_by_text('入职招聘市场',exact=True).is_visible();page.locator('[data-action=selectFirm][data-args*=vector]').click();page.locator('[data-action=selectFirm][data-args*=kepler]').click();assert page.get_by_text('3/3',exact=True).is_visible();page.get_by_role('button',name='投递申请 →').click();assert page.get_by_role('button',name='提交面试',exact=True).count()==1;page.get_by_role('button',name='用未使用的后续数据检验',exact=True).click();page.get_by_role('button',name='交易成本与市场冲击',exact=True).click();page.get_by_role('button',name='提交面试',exact=True).click();assert page.get_by_role('button',name='接受并开始生涯 →').count()==3
 if os.environ.get('FSIM_SCREENSHOTS'):page.screenshot(path='/mnt/data/fsim-v04-offers.png',full_page=True)
 page.locator('[data-action=acceptEntry][data-args*=axis]').click();key='fsim-living-wall-street-v1';read=lambda:page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))');st=read();assert st['entryRecruitment']['accepted']=='axis' and len(st['entryRecruitment']['applications'])==3;assert st['rank']==1 and st['horizon']==12 and st['profile']['spent']==20 and st['profile']['prior']=='axis';assert page.get_by_role('button',name='查看完整履历').is_visible();page.get_by_role('button',name='查看完整履历').click();assert page.get_by_text('Northbridge Institute of Technology',exact=True).is_visible();assert page.get_by_text('Granite Analytics University',exact=True).is_visible();assert page.get_by_text('Crown School of Economics',exact=True).is_visible();assert page.get_by_text('初始技能 → 当前技能',exact=True).is_visible()
 if os.environ.get('FSIM_SCREENSHOTS'):page.screenshot(path='/mnt/data/fsim-v04-profile.png',full_page=True)
 with page.expect_download() as dl:page.get_by_role('button',name='导出履历 (TXT)').click()
 assert 'Northbridge Institute of Technology' in Path(dl.value.path()).read_text()
 page.get_by_role('button',name='总览',exact=True).click();page.get_by_role('button',name='执行计划并结算季度 →').click();assert read()['q']==1;assert read()['profile']==st['profile'];page.get_by_role('button',name='主菜单',exact=True).click() if injected else page.reload();page.get_by_role('button',name='继续游戏').click();assert read()['q']==1;assert page.get_by_role('button',name='查看完整履历').is_visible()
 for name in ['项目中心','金融市场','能力成长','职业市场','个人履历','生涯档案','总览']:page.get_by_role('button',name=name,exact=True).first.click()
 page.get_by_role('button',name='能力成长',exact=True).click();assert page.get_by_text('金融知识图谱',exact=True).is_visible();page.locator('[data-action=filterAtlas][data-args*=data]').click();assert page.locator('.topic-card').count()==5;page.locator('[data-action=filterAtlas][data-args*=all]').click();assert page.locator('.topic-card').count()==30
 if os.environ.get('FSIM_SCREENSHOTS'):page.screenshot(path='/mnt/data/fsim-v04-atlas.png',full_page=True)
 ready=page.locator('.topic-card.ready button:not([disabled])');before=read();assert ready.count()>0;ready.first.click();assert len(read()['knowledge'])==len(before['knowledge'])+1 and read()['ap']==before['ap']-1
 page.get_by_role('button',name='English',exact=True).click();page.get_by_role('button',name='Personal CV',exact=True).click();assert page.get_by_text('Education',exact=True).is_visible()
 assert not errors,errors
 print('PASS: '+('injected browser/storage, menu resume' if injected else 'served browser, actual localStorage reload/resume')+', character creation, budget guard, auto talents, three applications, shared interview, offer acceptance, CV details/export, knowledge atlas, quarterly settlement, language and navigation')
 b.close()
server.shutdown()

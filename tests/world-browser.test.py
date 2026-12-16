from playwright.sync_api import sync_playwright
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'],headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept())
 page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=String(v)}}})")
 page.set_content((ROOT/'index.html').read_text(),wait_until='domcontentloaded')
 key='fsim-living-wall-street-v1'
 read=lambda:page.evaluate(f'JSON.parse(localStorage.getItem("{key}"))')
 page.evaluate("""()=>{const s=FSIM.newGame({seed:42,name:'Alex Morgan',route:'quant',firm:'axis',bg:'mfe',school:'northbridge',undergrad:'crown',profile:{major:'math',prior:'vector',years:2,interns:['axis','']},horizon:12});localStorage.setItem('fsim-living-wall-street-v1',JSON.stringify(s));}""")
 page.get_by_role('button',name='主菜单',exact=True).click() if page.get_by_role('button',name='主菜单',exact=True).count() else page.get_by_role('button',name='English',exact=True).click()
 if page.get_by_role('button',name='中文',exact=True).count():page.get_by_role('button',name='中文',exact=True).click()
 page.get_by_role('button',name='继续游戏').click();assert read()['world']['people'] and len(read()['world']['people'])==80
 page.get_by_role('button',name='动态华尔街',exact=True).click();assert page.get_by_role('heading',name='动态华尔街',exact=True).is_visible();assert page.locator('.npc-card').count()==5
 if os.environ.get('FSIM_SCREENSHOTS'):page.screenshot(path='/mnt/data/fsim-v05-world.png',full_page=True)
 page.get_by_role('button',name='所有人',exact=True).click();assert page.locator('.npc-card').count()==12;page.get_by_role('button',name='下一页',exact=True).click();assert page.get_by_text('2 / 7',exact=True).is_visible();page.get_by_role('button',name='校友',exact=True).click();assert page.locator('.npc-card').count()>0
 page.get_by_role('button',name='我的团队',exact=True).click();boss=page.evaluate("()=>FSIM.manager(JSON.parse(localStorage.getItem('fsim-living-wall-street-v1'))).id")
 page.locator('[data-action=viewPerson][data-args*='+boss+']').click();assert page.get_by_role('heading',name='职业发展记录',exact=True).is_visible();before=read();rel=lambda st,nid:next(x for x in st['world']['people'] if x['id']==nid)['relationship']
 page.get_by_role('button',name='主管沟通 · 信任 +6',exact=True).click();after=read();assert after['ap']==before['ap']-1 and rel(after,boss)==min(rel(before,boss)+10,100);assert page.get_by_role('button',name='职业交流 · 关系 +12',exact=True).is_disabled()
 if os.environ.get('FSIM_SCREENSHOTS'):page.locator('.person-detail').screenshot(path='/mnt/data/fsim-v05-person.png')
 page.get_by_role('button',name='关闭',exact=True).click();page.locator('[data-action=firmRoster][data-args*=vector]').click();assert page.locator('.npc-card').count()==5 and 'Vector Ridge' in page.locator('.npc-card').first.inner_text()
 page.get_by_role('button',name='项目中心',exact=True).click();page.locator('[data-action=openProject][data-args*=value]').click();st=read();pr=st['projects'][0];assert pr['partner'];assert page.get_by_text('每次行动质量',exact=False).first.is_visible();page.locator('[data-action=projectWork][data-args*=work]').first.click();st=read();assert st['projects'][0]['contributors'][pr['partner']]==1
 if os.environ.get('FSIM_SCREENSHOTS'):page.locator('.team-assignment').first.screenshot(path='/mnt/data/fsim-v05-team.png')
 page.get_by_text('调整分工',exact=True).click();page.get_by_role('button',name='独立完成 · 0 AP',exact=True).click();assert read()['projects'][0]['partner'] is None and read()['projects'][0]['contributors'][pr['partner']]==1
 page.get_by_role('button',name='动态华尔街',exact=True).click();page.get_by_role('button',name='改为默认独立',exact=True).click();assert not read()['world']['autoTeam'];page.get_by_role('button',name='开启自动合作',exact=True).click();assert read()['world']['autoTeam']
 page.get_by_role('button',name='总览',exact=True).click();page.get_by_role('button',name='执行计划并结算季度 →').click();assert read()['q']==1;assert read()['world']['people'][0]['experience']==before['world']['people'][0]['experience']+1
 page.get_by_role('button',name='主菜单',exact=True).click();page.get_by_role('button',name='继续游戏').click();assert read()['q']==1 and len(read()['world']['people'])==80
 page.get_by_role('button',name='English',exact=True).click();page.get_by_role('button',name='People & firms',exact=True).click();assert page.get_by_role('heading',name='Employer landscape',exact=True).is_visible();page.get_by_role('button',name='Career',exact=True).click();assert page.get_by_text('Hiring outlook',exact=False).count()>0
 assert not errors,errors
 print('PASS: injected browser world directory, alumni, pagination, firm roster, NPC profile, contact/AP guard, team quality and attribution, solo toggle, auto-team policy, quarterly progression, menu resume and bilingual UI.')
 b.close()

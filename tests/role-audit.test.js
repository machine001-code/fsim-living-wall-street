const E=require('../src/engine.js'), A=require('node:assert/strict');
const clone=x=>JSON.parse(JSON.stringify(x));
const set=x=>new Set(x.split(' '));
const fundRoles=set('buyout growth infra vc'), peRoles=set('buyout growth infra'), mandateRoles=set('multi equity fixed alpha'), directRoles=set('multi alpha ma dcm rx buyout growth infra');
const expectLabs={multi:['bond'],equity:[],fixed:['bond'],amrisk:['bond'],client:[],fundops:[],alpha:['quant','bond'],qtrade:['quant'],qdev:['quant'],modelrisk:['quant'],qdata:['quant'],qops:[],ma:['deal'],ecm:['deal'],dcm:['bond','deal'],rx:['bond','deal'],coverage:['deal'],ibcontrol:[],buyout:['deal'],growth:['deal'],infra:['deal'],valuecreation:[],peir:[],pecontrol:[],vc:['deal'],strategy:['deal'],audit:[]};
const options=d=>{const f=E.firms.find(f=>E.firmDepartments[f.id].includes(d.id));return {seed:42,name:'Role test',route:d.route,department:d.id,firm:f.id,bg:d.route==='quant'?'phd':'msc',school:'metropolitan',undergrad:'metropolitan',horizon:12,profile:{major:d.route==='quant'?'physics':'econ',graduateSubject:d.route==='quant'?'physics':'finance',prior:f.id,priorDept:d.id,years:2,talents:{quant:2,valuation:2,risk:2,communication:2,deal:1}}};};
let checked=0;
for(const d of Object.values(E.departments)){
 const s=E.newGame(options(d)); A.ok(E.inspectSave(clone(s)),d.id);A.equal(s.mandate>0,mandateRoles.has(d.id),d.id+' mandate');A.equal(s.fundCapital>0,peRoles.has(d.id),d.id+' PE capital');A.equal(!!E.fundInfo(s),fundRoles.has(d.id),d.id+' fund');
 for(const rank of [0,1,2,3]){const a=clone(s);a.rank=rank;A.equal(E.directAuthority(a),rank>=2&&directRoles.has(d.id),d.id+' direct '+rank);A.equal(E.allocation(a,[100,0,0,0,0]).ok,rank>=2&&d.id==='multi',d.id+' allocate '+rank);A.equal(E.equityTradeAuthority(a),rank>=2&&d.id==='multi',d.id+' equity trade '+rank);A.deepEqual(['quant','bond','deal'].filter(k=>E.labAccess(a,k)),expectLabs[d.id],d.id+' tools');}
 const c=E.serviceCase(s);A.ok(c?.enabled,d.id+' case');const ap=s.ap;A.ok(!E.serviceSubmit(s,'wrong',c.answer,c.correct).ok);A.ok(!E.serviceSubmit(s,c.id,NaN,c.correct).ok);A.equal(s.ap,ap);A.ok(E.serviceSubmit(s,c.id,c.answer,c.correct).ok);A.equal(s.ap,ap-2);A.ok(!E.serviceSubmit(s,c.id,c.answer,c.correct).ok);A.equal(s.ap,ap-2);
 const bad=clone(s);bad.department.pending[0].service.dept=d.id==='audit'?'strategy':'audit';A.ok(!E.inspectSave(bad),d.id+' cross-role memo');
 if(c.roleCase){const tamper=clone(s);tamper.department.pending[0].service.answer+=1;A.ok(!E.inspectSave(tamper),d.id+' changed answer');}
 A.ok(E.quickQuarter(s).ok);A.ok(s.department.history.at(-1).results.find(x=>x.service)?.pass,d.id+' correct memo');A.ok(E.inspectSave(clone(s)));const c2=E.serviceCase(s);A.ok(c2?.enabled);A.ok(E.serviceSubmit(s,c2.id,c2.answer,2).ok);A.ok(E.quickQuarter(s).ok);A.ok(!s.department.history.at(-1).results.find(x=>x.service)?.pass,d.id+' unsafe memo');A.ok(E.inspectSave(clone(s)));checked++;
}
A.equal(checked,27);console.log('PASS: 27 individually specified roles; four rank-level permission probes per role, employer capital scope, specialist tool scope, duplicate/invalid AP handling, cross-role/tampered records, correct and unsafe conclusions.');

const E=require('../src/engine.js'),assert=require('node:assert/strict');
assert.equal(E.newGame({seed:1}).horizon,12);
const clone=x=>JSON.parse(JSON.stringify(x));
let runs=0,quarters=0;
for(const route of Object.keys(E.paths))for(const horizon of E.horizons)for(const plan of Object.keys(E.plans))for(const seed of [3,42,717]){
 let s=E.newGame({route,horizon,plan,seed,school:'northbridge',bg:'mfe',goal:plan==='expert'?'expert':plan==='delivery'?'delivery':plan==='sustainable'?'balance':'promotion'});
 while(!s.ended){const prior=clone(s),ops=E.planActions(s,plan);assert.deepEqual(s,prior,'preview must be read-only');assert.ok(ops.reduce((a,o)=>a+o.ap,0)<=s.ap);assert.ok(E.quickQuarter(s,plan).ok);assert.equal(s.q,prior.q+1);assert.ok(E.inspectSave(clone(s)));assert.ok(s.health>=0&&s.health<=100);assert.ok(s.ap>=0&&s.ap<=8);assert.ok(s.projects.length<=3);quarters++;}
 assert.equal(s.q,horizon);assert.equal(s.annual.length,horizon/4);assert.equal(s.checkpoints.length,1);assert.ok(typeof s.checkpoints[0].met==='boolean');assert.ok(!E.quickQuarter(s).ok);assert.ok(!E.quickYear(s).ok);runs++;
}
for(const route of Object.keys(E.paths)){let a=E.newGame({route,horizon:12,seed:42}),b=clone(a);for(let i=0;i<12;i++){assert.ok(E.quickQuarter(a,'balanced').ok);assert.ok(E.quickQuarter(b,'balanced').ok);}assert.deepEqual(a,b);}
let s=E.newGame({seed:6,horizon:12});let start=s.q;assert.ok(E.quickYear(s).ok);assert.ok(s.q>start&&s.q<=4);while(!s.ended)E.quickQuarter(s);let checkpoint=clone(s.checkpoints[0]),cash=s.cash;assert.ok(E.extendCareer(s).ok);assert.equal(s.q,12);assert.equal(s.horizon,20);assert.equal(s.cash,cash);assert.deepEqual(s.checkpoints[0],checkpoint);while(!s.ended)E.quickQuarter(s);assert.equal(s.checkpoints.length,2);assert.ok(E.extendCareer(s).ok);assert.equal(s.horizon,40);
let x=E.newGame({seed:7,route:'quant',bg:'mfe'});for(const k of ['horizon','firstHorizon','goal','plan','credentials','checkpoints','lastBatch','profile'])delete x[k];assert.ok(E.inspectSave(x));assert.equal(x.horizon,40);assert.ok(E.quickQuarter(x).ok);assert.equal(x.q,1);
let y=E.newGame({seed:77,route:'ib',horizon:12,bg:'mba',profile:{prior:'corporate',years:3}});assert.ok(E.openProject(y,'ma').ok);assert.ok(E.bulkWork(y,y.projects[0].id,3).ok);assert.equal(y.ap,4);assert.ok(E.executePlan(y,'delivery').ok);assert.equal(y.q,0);assert.ok(E.advance(y).ok);assert.equal(y.q,1);
let z=E.newGame({seed:4,horizon:12});z.offers.push({id:'axis',rank:0,expires:2});assert.ok(!E.quickYear(z).ok);assert.equal(z.q,0);
assert.ok(!E.inspectSave({...clone(z),horizon:7}));assert.ok(!E.inspectSave({...clone(z),goal:'bad'}));assert.ok(!E.inspectSave({...clone(z),credentials:['fake']}));
console.log(`PASS: ${runs} full auto-plan careers (${quarters} quarters), four deterministic replays, preview immutability, AP budget, goal / checkpoint, extensions, legacy save migration, mixed manual play and fast-forward offer stop.`);

'use strict';
const E=require('../src/engine'),A=require('node:assert/strict'),clone=x=>JSON.parse(JSON.stringify(x));
const original=require('./mfe-legacy-v101.json');
A.equal(E.VERSION,'1.0');
let s=clone(original);A.ok(E.inspectSave(s));A.equal(s.fundCapital,0);A.deepEqual({...s,fundCapital:original.fundCapital},original);A.ok(E.extendCareer(s).ok);const history=clone(s.history);
A.ok(E.advance(s).ok);let book=s.quantBook.execution;A.ok(book.open.length);A.ok(E.inspectSave(clone(s)));A.deepEqual(s.history.slice(0,history.length),history);
let strategy=s.strategies.find(st=>!st.riskHold&&book.open.some(x=>x.labId===st.labId));A.ok(strategy);let old=s.quantBook.execution.open.find(x=>x.labId===strategy.labId);let oldId=strategy.labId;
// Request a zero allocation at the next committee meeting. Current settlement remains unchanged.
let weights=s.strategies.map(st=>({id:st.id,weight:st.id===strategy.id?0:st.weight}));A.ok(E.quantRequest(s,'weights',weights).ok);let pre=clone(s.history);A.ok(E.advance(s).ok);A.deepEqual(s.history.slice(0,pre.length),pre);A.equal(s.strategies.find(st=>st.labId===oldId).weight,0);
let exposure=s.quantBook.execution.open.find(x=>x.labId===oldId);A.ok(exposure);let expected=exposure.capital*exposure.positions.reduce((a,v)=>a+Math.abs(v),0)*exposure.rate;
let control=clone(s);control.quantBook.execution.open=control.quantBook.execution.open.filter(x=>x.labId!==oldId);A.ok(E.advance(s).ok);A.ok(E.advance(control).ok);A.deepEqual(s.market,control.market);let row=E.executionInfo(s).latest,exit=row.details.find(x=>x.labId===oldId&&x.type==='exit');A.ok(exit);A.ok(Math.abs(exit.adjustment-expected)<1e-7);A.ok(row.exit>=expected-1e-7);A.equal(s.lab.records.find(r=>r.id===oldId).forward.at(-1).q,s.q-1);A.ok(!s.quantBook.execution.open.some(x=>x.labId===oldId));A.ok(s.last.alpha<=control.last.alpha);A.ok(E.inspectSave(clone(s)));
A.ok(E.advance(s).ok);A.ok(!E.executionInfo(s).latest.details.some(x=>x.labId===oldId&&x.type==='exit'),'retired sleeve charged twice');
let bad=clone(s);bad.quantBook.execution.history.at(-1).exit=-1;A.equal(E.inspectSave(bad),false);bad=clone(s);bad.quantBook.execution.open[0]&&(bad.quantBook.execution.open[0].positions=[1]);if(bad.quantBook.execution.open.length)A.equal(E.inspectSave(bad),false);
// Resize an existing sleeve while its book carries positions; compare against known first-boundary ledger identity.
let v=clone(original);E.inspectSave(v);E.extendCareer(v);E.advance(v);let st=v.strategies.find(x=>!x.riskHold);A.ok(E.quantRequest(v,'weights',v.strategies.map(x=>({id:x.id,weight:x.id===st.id?Math.max(5,x.weight-15):x.weight}))).ok);E.advance(v);E.advance(v);let r=E.executionInfo(v).latest;A.ok(r.details.some(x=>x.type==='resize'));A.ok(Math.abs(r.adjustment-r.resize-r.exit)<1e-6);A.ok(E.inspectSave(clone(v)));
for(let bad of [null,[],{}, {q:1}, {strategies:[null], lab:{records:[]}}, {quantBook:{execution:{open:null}}}]) A.equal(E.inspectSave(bad),false);
console.log('PASS: release naming, legacy history preservation, deferred zero allocation, real exit cost and no double charge, capital resizing reconciliation, malformed save rejection.');console.log('Exit cost ($M)',exit.adjustment,'alpha',s.history.at(-2).alpha,'control',control.last.alpha,'resize correction ($M)',r.resize);

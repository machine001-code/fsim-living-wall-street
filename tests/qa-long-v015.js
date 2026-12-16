const E=require('../src/engine'),assert=require('node:assert/strict'),fs=require('node:fs');const out=process.env.FSIM_QA_OUT||'qa-output';fs.mkdirSync(out,{recursive:true});
const results=[],issues=[];const save=()=>fs.writeFileSync(out+'/matrix.json',JSON.stringify({results,issues},null,2));
for(const [department,d] of Object.entries(E.departments))for(const [seed,plan,horizon] of [[17,'balanced',40],[42,'delivery',40],[123,'sustainable',80]]){
 const firm=E.firms.find(f=>E.firmDepartments[f.id].includes(department)).id,quant=d.route==='quant';const opts={seed,route:d.route,department,firm,bg:quant?'mfe':'college',school:quant?'northbridge':'lakeside',undergrad:quant?'crown':'lakeside',profile:{major:quant?'math':'finance',prior:firm,priorDept:department,years:2,talents:quant?{quant:3,risk:3,markets:2}:{valuation:3,deal:2,communication:3,risk:2}},horizon:40,goal:'promotion',plan};
 let s=E.newGame(opts),settled=0,breaks=0,invalid=0,blocked=0,firstInvalid=null,rankHistory=[],maxRep=s.rep;try{
 assert.ok(E.inspectSave(JSON.parse(JSON.stringify(s))));
 while(s.q<horizon){if(s.ended){assert.ok(E.extendCareer(s).ok);continue;}
 const q=s.q,oldWorked=E.workedQuarters(s),wasBreak=E.betweenJobs(s),prevCash=s.cash;let r=E.quickQuarter(s,plan);if(!r.ok){blocked++;throw Error('quarter blocked at '+q+': '+JSON.stringify(r))};assert.equal(s.q,q+1);settled++;
 if(!E.inspectSave(JSON.parse(JSON.stringify(s)))){invalid++;firstInvalid??=s.q;throw Error('Save invalid at '+s.q)};
 for(const k of ['cash','health','stress','rep','performance','trust','mandate','fundCapital','ap'])assert.ok(Number.isFinite(s[k]),'nonfinite '+k);assert.ok(s.ap>=0&&s.ap<=8);assert.ok(s.health>=0&&s.health<=100);assert.ok(s.rep>=0&&s.rep<=100);if(wasBreak){breaks++;assert.equal(s.last.salary,0);assert.equal(s.last.bonus,0);assert.equal(E.workedQuarters(s),oldWorked)};
 if(s.rank!==rankHistory.at(-1)?.rank)rankHistory.push({q:s.q,rank:s.rank});maxRep=Math.max(maxRep,s.rep);
 }assert.equal(s.history.length,horizon);assert.ok(s.ended);}
 catch(err){issues.push({department,seed,plan,q:s.q,message:err.message,stack:err.stack});fs.writeFileSync(`${out}/failure-${department}-${seed}.json`,JSON.stringify(s));}
 results.push({department,firm,seed,plan,horizon,settled,breaks,invalid,blocked,firstInvalid,rank:s.rank,rankHistory,rep:s.rep,maxRep,health:s.health,stress:s.stress,cash:s.cash,projects:s.completed.length,approvals:s.completed.filter(p=>p.result==='success').length,holdings:s.holdings.length,firmRevenue:s.firmRevenue,capital:s.fundCapital,mandate:s.mandate,ended:s.ended,goal:E.goalInfo(s).met});save();console.log(department,seed,settled,s.rank,s.rep,s.cash,issues.length);
}
console.log('MATRIX',results.length,results.reduce((n,x)=>n+x.settled,0),'issues',issues.length);

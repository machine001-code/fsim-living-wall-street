const E=require('../src/engine'),X=require('../src/extras');
const test=(id,difficulty,seed)=>{let q=X.createQuest(id,difficulty,seed),s=q.game,def=X.questSpec(id,difficulty);let attempts=[];while(X.questProgress(q).status==='active'){
 const work=(name,args)=>{let r=E[name](s,...args);attempts.push({q:s.q,name,ok:r.ok,msg:r.message.en});return r.ok;};
 if(def.group==='cases'){let c=E.serviceCase(s);if(c?.enabled)work('serviceSubmit',[c.id,c.answer,c.correct]);}
 if(id==='quantResearch'){let sig=['value','momentum','quality','lowvol','reversal','pairs'][s.q%6];work('submitQuantLab',[0,{signal:sig,universe:'broad',size:25,rebalance:3,capacity:30,construction:'equal',execution:'balanced'}]);}
 if(id==='creditReview')work('submitBondLab',[0,['fjord','cobalt','boreal','ever'][s.q%4],5,100,100,'overweight']);
 if(id==='equityReview'){let issuer=['aster','glint','dawn','ever','cobalt'][s.q%5];work('companyResearch',[issuer]);work('publishView',[issuer,5,10,2]);}
 if(id==='dealModel')work('submitDealLab',[0,{kind:'ma',issuer:['aster','glint','dawn','ever'][s.q%4],multiple:9,growth:5,leverage:3,stake:20}]);
 if(id==='technique'){while(s.ap>2&&E.techniqueReady(s,'python'))work('practiceTechnique',['python']);}
 if(id==='credential'){for(let c of E.credentials){if(s.credentials.includes(c.id))continue;for(let [k,v] of Object.entries(c.req))while(s.ap>2&&s.skills[k]<v){if(!work('study',[k]))break;}if(s.ap>=2)work('qualify',[c.id]);if(s.ap<=2||s.credentials.length>=def.target)break;}}
 if(id==='vcInvest'){const f=E.fundInfo(s),available=E.startupCatalog.map(x=>x.id).filter(id=>!f.positions.some(h=>h.issuer===id)&&s.companies.startups.some(c=>c.id===id&&c.status==='private'&&c.cash>0));for(let issuer of available){let model=E.dealModel(s,0,{kind:'vc',issuer,stake:5});if(!model||model.invest>f.cash||model.invest>Math.max(5,f.called*.35))continue;if(work('submitDealLab',[0,{kind:'vc',issuer,stake:5}])){work('requestFund',['invest',s.lab.records.at(-1).id]);break;}}}
 if(id==='clientRenew'){for(let a of E.clientsInfo(s).accounts){if(s.ap<3)break;if(a.state==='active')work('clientAction',[a.id,'service']);else if(['prospect','lost'].includes(a.state))work('clientAction',[a.id,'pitch']);}let c=E.serviceCase(s);if(c?.enabled)work('serviceSubmit',[c.id,c.answer,c.correct]);}
 if(!work('quickQuarter',['balanced']))throw Error('advance failed');if(!X.inspectQuest(q))throw Error('invalid q '+s.q);
 }
 let p=X.questProgress(q);return {id,difficulty,seed,status:p.status,q:s.q,value:p.value,target:p.target,failed:attempts.filter(x=>!x.ok).slice(0,8)};
};
const assert=require('node:assert/strict');let outcomes=[];for(let d of X.templates)for(let diff of Object.keys(X.difficulties)){let out=test(d.id,diff,42);assert.equal(out.status,'success',JSON.stringify(out));outcomes.push(out);}console.log('PASS: all 60 quest/difficulty combinations completed with engine actions and fixed seed 42.');console.log(JSON.stringify(outcomes.map(({failed,...x})=>x)));

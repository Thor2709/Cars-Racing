// Distance, lapping traffic, exact gate interpolation and finish order.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const base=path.resolve(__dirname,'..');
const {L,road,control}=require('../build/circuit.json');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(process.env.WASM||base+'/build/engine.wasm'))).exports;
const array=(name,n,k=1)=>Array.from({length:k},(_,i)=>new Float32Array(w.memory.buffer,w[name]()+4*n*i,n));
array("track",4096*13)[0].set(road.flat());
const state=array('states',34,8),score=array('score_data',8,8),splits=array('timing',4,8);
const finish=Math.fround(Math.fround(L)+Math.fround(control));
const tests=process.argv.slice(2),run=[];
function race(id,laps,mix,ai=1){
 w.use_mixed(+mix);
 w.distance_laps(laps,ai);
 w.reset(L);
 const history=state.map(()=>[]),edge=state.map(()=>0),pass=state.map(()=>0);
 const grid=state.map((s,j)=>w.grid_id(id,j));
 assert(score.every(x=>x.every(v=>!v))&&state.every(s=>!s[16]));
 let n=0,stops=0;
 const limit=laps*120*263;
 const prev=state.map(q=>q[0]);
 for(;n<limit;n++){
   w.tick(0,0,0,1,id,0);
   let complete=0;
   for(let j=0;j<8;j++){
     const a=state[j],h=score[j],runs=history[j],s=a[0];
     if(a[16])complete++;
     if(n%30===0){
       assert(a.every(Number.isFinite),'invalid physics');
       assert(h.every(Number.isFinite),'invalid timing');
       if(n>1000&&a[2]<2&&!a[16])stops++;
       if(!a[16]&&Math.abs(a[1])>road[Math.round(s*4096/L)&4095][5])edge[j]++;
     }
     if(h[0]>runs.length){
        assert.equal(h[0],runs.length+1);
        const last=h[2];
        assert(Math.abs(h[4]+h[5]+h[6]-last)<.002);
        assert(h[4]>12&&h[5]>12&&h[6]>12&&h[7]>65);
        assert(last>80&&last<259);
        runs.push(last);
        assert(Math.abs(Math.min(...runs)-h[3])<.002);
        assert(Math.abs(h[1]-runs.reduce((x,y)=>x+y,0))<.008);
        assert(prev[j]<finish);
        if(h[0]<laps){
          assert(!a[16]&&Math.abs(s-control)<1.1);
          assert(splits[j].every(x=>x===0));
          pass[j]++;
        }else{
          assert.equal(a[16],h[1]);assert(s>=finish,"Interrupted finish "+s+" / "+finish);
          assert(h.slice(4).every((v,n)=>v===splits[j][n]));
        }
     }
     prev[j]=s;
   }
   if(n%240===0)assert.equal(new Set(state.map((s,j)=>w.rank_of(j))).size,8);
   if(complete===8)break;
 }
 const order=state.map((s,j)=>[grid[j],s[16],w.rank_of(j)]).sort((a,b)=>a[2]-b[2]);
 console.log('Grid',id,'laps',laps,'mixed',!!mix,'AI',ai,'first',order[0][1].toFixed(2),'last',order[7][1].toFixed(2),'stops',stops,'off',edge.join('/'));
 assert(n<limit&&pass.every(n=>n===laps-1)&&history.every(r=>r.length===laps),'race unfinished '+JSON.stringify(history.map(r=>r.length)));
 for(let i=1;i<8;i++)assert(order[i][1]>=order[i-1][1]);
 assert.equal(w.rank_of(0),w.rank());
 assert.equal(stops,0);
 run.push({id,laps,mixed:!!mix,paceFactor:ai,grid,lapTimes:history.map(r=>r.map(x=>+x.toFixed(3))),trackCentreExcursionSamples:edge,order:order.map(([i,t,p])=>({id:i,time:+t.toFixed(3),position:p}))});
}
for(const arg of tests.length?tests:['0/2/0/1','13/3/1/1','10/5/0/.9'])race(...arg.split('/').map(Number));
if(process.env.STINT_REPORT)fs.writeFileSync(base+'/docs/'+process.env.STINT_REPORT+'.json',JSON.stringify(run,null,2)+'\n');
console.log("All multi-lap tests passed");

// Run from any folder. Verify the cutoff on initial entry and in a running tab.
// The offline entry point is intentionally independent of the site launcher.
const fs=require('fs'), assert=require('node:assert/strict'),vm=require('node:vm')
const source=n=>fs.readFileSync(__dirname+'/../build/'+n,'utf8');
const script=source('window.js')+'\nthis.allowed=inWindow; this.start=siteClock;'
const stop=Date.parse('2027-01-30T23:00:00Z')
const instant=(s)=>new Intl.DateTimeFormat('en-CA',{dateStyle:'medium',timeStyle:'short',hourCycle:'h23',timeZone:'Europe/Amsterdam'}).format(s)
async function test(local,server,ok,expected,countdown){
 let now=local,reset=0,landing=0
 const ctx={Date:{parse:Date.parse,now:()=>now},AbortSignal,
  document:{title:'Game',body:{replaceChildren(){reset++},append(){landing++}},createElement:()=>({style:{},append(){}})},
  fetch:async (url,opt)=>{
    assert.match(url,/^\.\/index\.html\?check=\d+$/)
    assert.equal(opt.method,'HEAD')
    if(server==='none')throw Error('No connection')
    return {ok,headers:{get:k=>k==='date'?server:null}}
  }
 }
 vm.runInNewContext(script,ctx)
 let live=await ctx.start()
 assert.equal(live,expected)
 if(live){assert.equal(landing,0);now+=countdown-1;assert.equal(ctx.allowed(),true);now++;assert.equal(ctx.allowed(),false)}
 now-=800000
 assert.equal(ctx.allowed(),false);assert.equal(reset,1)
 assert.equal(landing,1);assert.match(ctx.document.title,/closed/)
}
;(async()=>{
 await test(stop-1,'none',false,true,1)
 await test(stop,'none',false,false)
 await test(stop+10000,new Date(stop-5000).toUTCString(),true,true,5000)
 await test(stop-25000,new Date(stop).toUTCString(),true,false)
 await test(stop-1,'not a date',true,true,1)
 await test(stop+1,new Date(stop-5000).toUTCString(),false,false)
 assert(!source('bundle.cjs').includes('window.js'))
 assert(source('site.cjs').includes('siteClock()'))
 console.log('6 time boundary checks passed',instant(stop-1),'→',instant(stop))
})().catch(err=>{console.error(err);process.exitCode=1})

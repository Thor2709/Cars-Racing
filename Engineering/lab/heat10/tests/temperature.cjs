// Compare 09 A / 10 A on matched roads. No initial pedal ramp, brake pre-fill,
// repeated wheel initialization or replacement of the force equations.
// Usage: node tests/temperature.cjs Results.json [first id] [last id] [path to wasm]
// The 34, 24, 16 and 4-float memories retain the baseline public ABI.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const output=process.argv[2];
const root=path.resolve(__dirname,'../build');
const bytes=fs.readFileSync(process.argv[5]||path.join(root,'engine.wasm'));
const api=new WebAssembly.Instance(new WebAssembly.Module(bytes)).exports;
const count=api.catalogue_len(), hz=120;
const view=(method,width)=>new Float32Array(api.memory.buffer,api[method](),width);
const road=view('track',4096*13),field=view('states',34*8),a=field.subarray(0,34),d=view('drive_data',24);
const p=view('patch_data',16*4),air=view('aero_data',4),motor=view('power_data',8);
const details=api.corner_data?view('corner_data',4*api.corner_stride()):null;
const rig=fs.readFileSync(path.join(root,'packed/chassis.rs'),'utf8').split('\n').filter(l=>l.trim().startsWith('[')).map(x=>JSON.parse(x.trim().slice(0,-1)));
assert.equal(rig.length,count);
const roadSpec=JSON.parse(fs.readFileSync(path.join(root,'production.json')));
const scale=[1260,1450,1210,1520,1480,1340,1650,1500,...roadSpec.map(q=>q.weight)];
const ids=Array.from({length:count},(_,j)=>j),fronts=[.5,.5,.5,.5,.5,.5,.5,.5,...roadSpec.map(q=>q.front/100)];
const sum=arr=>arr.reduce((a,b)=>a+b,0),mean=arr=>sum(arr)/Math.max(1,arr.length);
const rnd=(q,n=4)=>{assert(Number.isFinite(q),'nonfinite '+q);return +q.toFixed(n)};
const ms=v=>v/3.6,abs=Math.abs, wheels=[0,1,2,3];
const surface={grade:0,bank:0,bump:0,width:9,kerb:0,line:0};
let id;
function step(gas=0,brake=0,steer=0){
 for(let j=1;j<8;j++){field[34*j]=-700-165*j;field[34*j+16]=999}
 api.tick(gas,brake,steer,0,id,0);
 assert(Number.isFinite(a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[8]+a[9]+d[16]+d[19]));
}
function spin(v){a[2]=v; for(const k of wheels)a[26+k]=v/rig[id][3+k]}
function start(i,speed=0,aids=7,options={}){
 id=i;
 const {grade,bank,bump,width,kerb,line}={...surface,...options};
 // A surveyed section is about 1.04 m long. Use a 1 m synthetic grid,
 // away from any course-specific bank overrides and the finish line.
 for(let n=0;n<4096;n++){
  const h=bump&&Math.abs(n-118)<=2 ? bump*.5*(1+Math.cos((n-118)*Math.PI/2)):0;
  road.set([n,0,h+grade*(n-80),bank,0,width,0,0,0,kerb,kerb,line,0],n*13);
 }
 api.distance_laps(1,1);api.use_mixed(0);api.controls(1,1,0,1,options.bias||0,aids);api.reset(4096);api.control_device(1,0);
 if(api.track_conditions)api.track_conditions(options.wet||0,options.roadC??32,options.airC??20);
 if(options.flat&&api.test_surface){
  api.test_surface(options.left??1,options.right??1,options.divide??0,options.line??0);
 }
 a[0]=80;a[1]=options.y||0;
 for(let k=0;k<104;k++)step(0,0);
 a[0]=80;a[1]=options.y||0;a[3]=a[4]=a[5]=0;
 spin(speed);
 if(speed&&id>=8){
  const car=roadSpec[id-8];
  const gear=car.gears.findIndex(g=>speed*car.finalDrive*g*60/(2*Math.PI*rig[id][5]) < car.shift*.85);
  a[15]=gear===-1?car.gears.length:gear+1;
 }
}

const n=api.corner_stride(),xs=(k)=>wheels.map(w=>details[w*n+k]), avg=k=>mean(xs(k));
const e=view('energy_data',4*api.energy_stride()), water=view('surface_data',4*8);
const therm=api.thermal_data?view('thermal_data',4*api.thermal_stride()):null;
const meta={sha256:createHash('sha256').update(bytes).digest('hex'),version:therm?'10':'09',rate:hz,
 protocol:'All 100 km/h except wet80. State set once at 80 m on flat straight after 104 stationary ticks. Default brake balance, ABS/TC/ESC unless noted. Stop threshold 0.12 m/s. Controller input is 1 from tick one, no pressure reset. Uniform friction 1 unless otherwise noted. Temperatures preset only on test surface.',results:[]};
function trial(i,name,options){
 const speed=options.speed||100,aids=options.aids??7;
 const settings={flat:true,...options};
 start(i,ms(speed),aids,settings);
 if(settings.flat)api.test_film(options.film??-1,options.wear||0);
 if(options.temp!==undefined){
  assert(settings.flat&&api.test_tyre_temperature);
  api.test_tyre_temperature(options.temp);
 }
 api.pressure_setup(options.pressure||0,options.pressure||0);
 const x0=a[0],trace=[];
 let lift=0,minFade=1,peakYaw=0,lateral=0,locks=0,near=0,ticks=0,pulse=0,first=0;
 let pads=0,rub=0,rolling=0,pMax=0,tPeak=-100,peakRad=0,peakPitch=0,decel=0;
 let startP,startT,startKpa,metres,seconds,thottest=0,largestGradient=0;
 let inHold=Array(4).fill(false);
 let budget=0,sink=0,clamped=0,internal=0,identity=0,peakLeak=0,accumInput=0;
 let s80=null,s10=null,when80=0,when10=0;
 for(let j=0;j<1600;j++){
   const prevS=a[0],v=a[2];step(0,1,options.rack||0);ticks++;
   startP??=avg(0);startT??=mean(Array.from(d.slice(20,24)));startKpa??=avg(1);
   if(!first&&a[7]<-1)first=ticks;
   peakYaw=Math.max(peakYaw,abs(a[5]));
   lateral=Math.max(lateral,abs(a[1]));
   peakPitch=Math.max(peakPitch,abs(a[10])*180/Math.PI);
   if(v>4)decel=Math.max(decel,-a[7]/9.81);
   for(let w=0;w<4;w++){
    const l=w*n,off=w*16;
    if(v>5){near++;locks+=+(p[off+5]<-.95);lift+=+(p[off+8]<=25)}
    if(v>7&&p[off+10]>.018&&!inHold[w])pulse++;
    inHold[w]=p[off+10]>.018;
    minFade=Math.min(minFade,details[l+5]);pMax=Math.max(pMax,details[l+6]);
    tPeak=Math.max(tPeak,d[20+w]);peakRad=Math.max(peakRad,details[l+3]);
    pads+=details[l+28]/hz;rub+=details[l+2]/hz;
    rolling+=abs(details[l+22]*details[l+27])/hz;
    if(therm){
      const q=w*api.thermal_stride();
      const t0=therm[q],t1=therm[q+1],t2=therm[q+2];
      thottest=Math.max(thottest,t0,t1,t2);
      largestGradient=Math.max(largestGradient,Math.max(t0,t1,t2)-Math.min(t0,t1,t2));
      const heat=therm[q+6],road=therm[q+7],air=therm[q+8],keep=therm[q+9],trim=therm[q+10];
      accumInput+=heat/hz;budget+=road/hz;sink+=air/hz;internal+=keep/hz;clamped+=trim/hz;
      const balance=(heat-road-air-keep-trim)/hz;identity+=balance;peakLeak=Math.max(peakLeak,abs(balance));
    }
   }
   const coord=f=>prevS-x0+(a[0]-prevS)*f, t=f=>(j+f)/hz;
   if(v>ms(speed)*.8&&a[2]<=ms(speed)*.8&&s80===null){let f=(v-ms(speed)*.8)/(v-a[2]);s80=coord(f);when80=t(f)}
   if(v>ms(speed)*.1&&a[2]<=ms(speed)*.1&&s10===null){let f=(v-ms(speed)*.1)/(v-a[2]);s10=coord(f);when10=t(f)}
   if(j%6===0||a[2]<.12)trace.push([t(1),a[2]*3.6,a[0]-x0,-a[7],p[5],details[6],p[8],p[40],d[20],details[0],details[1],details[3],details[4],p[13],...(therm?Array.from(therm.slice(0,6)):[])].map(q=>rnd(q,4)));
   if (a[2]<.12){
     const f=(v-.12)/(v-a[2]);
     metres=coord(f);seconds=t(f);break;
   }
 }
 assert(metres>1&&metres<260&&s10>s80&&when10>when80,name+' id '+i);
 const result={id:i,name,speed,metres,seconds,mfdd:((.8*speed)**2-(.1*speed)**2)/(25.92*(s10-s80)),meanG:ms(speed)**2/(19.62*metres),peakG:decel,brakeOnset:first*1000/hz,
 lockPercent:100*locks/near,reliefEntries:pulse,maxYaw:peakYaw,maxDrift:lateral,peakPitch,lowLoadPct:100*lift/near,
 treadStart:startT,coreStart:startP,pressureStart:startKpa,pressureEnd:avg(1),treadEnd:mean(Array.from(d.slice(20,24))),coreEnd:avg(0),peakTread:tPeak,peakDisc:peakRad,padFade:minFade,peakHydraulic:pMax,
 brakeKJ:pads*.001,rubberKJ:rub*.001,rollingKJ:rolling*.001};
 if(options.rack)assert(peakYaw>.006,'no rack response');
 if(therm)Object.assign(result,{hotZone:thottest,maxWidthGradient:largestGradient,inputJ:accumInput,roadJ:budget,airJ:sink,retainedJ:internal,guardJ:clamped,netJ:identity,maxLeakJ:peakLeak});
 for(const k in result)if(typeof result[k]==='number')result[k]=rnd(result[k],5);
 if(process.env.LOG==='1'||['normal','wet','cold','hot','noAbs','soakedWorn'].includes(name))result.trace=trace;
 return result;
}
meta.columns=['seconds','km/h','metres','m/s2','slipFL','mpaFL','Nfl','Nrl','treadC','coreC','kPa','discC','padC','muY',...(therm?['leftC','centreC','rightC','gasC','rimC','effectiveC']:[])];
meta.cases={
 normal:{},generated:{flat:false},cold:{temp:20},coldWinter:{temp:4,airC:4,roadC:4},warm:{temp:70},hot:{temp:112},
 lowPressure:{pressure:-28},highPressure:{pressure:28},damp:{wet:.38,film:.31},wet:{wet:1,film:1},
 wet80:{wet:1,film:1,speed:80},worn:{wear:.92},wetWorn:{wet:1,film:1,wear:.92},
 soaked:{wet:1,film:3.25},soakedWorn:{wet:1,film:3.25,wear:.92},
 noAbs:{aids:6},split:{left:.37},turn:{rack:.065},turnWet:{rack:.065,wet:1,film:1},
};
const subset=process.env.CASES?.split(',');
for(let i=+(process.argv[3]||0);i<=+(process.argv[4]||16);i++){
 let group=Object.entries(meta.cases).filter(([k])=>!subset||subset.includes(k)).map(([name,opts])=>trial(i,name,opts));
 console.log(i,group.map(q=>rnd(q.metres)).join(' '));meta.results.push(...group);
}
fs.writeFileSync(output,JSON.stringify(meta)+'\n');

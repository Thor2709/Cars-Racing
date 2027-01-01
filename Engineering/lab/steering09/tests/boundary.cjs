// Replay matched dry Expert grids and examine footprint edge use, in metres.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const root=path.resolve(__dirname,'../build'),read=k=>fs.readFileSync(path.join(root,k)),{road,L}=JSON.parse(read('circuit.json')),bin=read('engine.wasm');
const signature=createHash('sha256').update(bin).digest('hex');
const w=new WebAssembly.Instance(new WebAssembly.Module(bin)).exports;
const arr=(method,size)=>new Float32Array(w.memory.buffer,w[method](),size);
arr('track',4096*13).set(road.flat());
const states=arr('states',8*34),cars=Array.from({length:8},(_,i)=>states.subarray(i*34,(i+1)*34));
const dims=read('packed/chassis.rs').toString().split('\n').filter(s=>s.startsWith('    [')).map(s=>JSON.parse(s.trim().slice(0,-1)));
const fmt=v=>+v.toFixed(5), lerp=(a,b,f)=>a+f*(b-a);
function detail(s,n){const u=s*4096/L,i=Math.floor(u);return lerp(road[i&4095][n],road[(i+1)&4095][n],u-i)}
const list=[];
function test(input){
 let [id,mode,wind,slot,to=1900,pace=1.025]=input;
 w.use_mixed(mode);w.distance_laps(1,pace);w.reset(L);w.track_conditions(0,32,20);w.wind_mode(wind);
 let grid=cars.map((c,i)=>w.grid_id(id,i));
 let [length,width]=dims[grid[slot]].slice(7,9);
 const rows=[],incidents=[];
 let margin=10,geo=10,track=10,recent=null,acc=0,intervals=0,worst=null;
 for(let tick=0;tick<20000;tick++){
  w.tick(0,0,0,1,id,0);
  let q=cars[slot],[s,y,u,v,h,r,steer,ax,ay]=q;
  let side=Math.cos(h)*v+Math.sin(h)*u;
  let roadWidth=road[Math.floor(s*4096/L)&4095][5],extent=(width*Math.abs(Math.cos(h))+length*Math.abs(Math.sin(h)))*.5;
  let spare=roadWidth-Math.abs(y)-extent;
  const k=detail(s,4);
  let body=Infinity;
  for(let a of [-1,1])for(let b of [-1,1]){
   let dx=length*.5*a*Math.cos(h)-width*.5*b*Math.sin(h),dy=length*.5*a*Math.sin(h)+width*.5*b*Math.cos(h);
   let x=s+dx/Math.max(.7,1-y*k);
   body=Math.min(body,detail(x,5)-Math.abs(y+dy-.5*k*dx*dx));
  }
  let row=[tick/120,s,y,u,v,h,r,steer,ax,ay,q[13],q[14],side,k,roadWidth,spare,body,detail(s,11),q[15]].map(fmt);
  if(tick%6==0&&s>1010)rows.push(row);
  if(spare<margin){margin=spare;worst=row}
  geo=Math.min(geo,body);
  if(spare<0){acc++;if(recent===null){intervals++;recent={start:row,minimum:row};incidents.push(recent)}
    if(recent.minimum[15]>spare)recent.minimum=row;recent.end=row}
  else recent=null;
  if(s>to||q[16]>0)break;
 }
 let item={input,grid,minimum:fmt(margin),geometricMinimum:fmt(geo),intervals,outside:acc,worst,incidents,rows};
 list.push(item);console.log(JSON.stringify([input,grid[slot],item.minimum,item.geometricMinimum,intervals,acc,worst.slice(0,4)]));
}
let inputs=process.argv[3]?JSON.parse(process.argv[3]):[[1,1,0,5,1485],[1,1,2,5,1485],[6,0,1,0,1820],[11,0,1,0,1820],[13,1,1,1,1315]];
for(let q of inputs)test(q);
fs.writeFileSync(process.argv[2],JSON.stringify({engine:signature,columns:'seconds s lane speed lateral heading yaw steer ax ay grip brake transverse k halfWidth standardClearance cornerClearance targetLane gear'.split(' '),cases:list})+'\n')

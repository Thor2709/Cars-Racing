// Run with node tests/bank06.cjs from apex. Test the actual WebAssembly exports.
const fs=require("node:fs"),assert=require("node:assert/strict");
const base=__dirname+"/..";
const {L,road}=require("../build/circuit.json");
const survey=require("../docs/Bank06Heights.json");
const study=require("../docs/Bank06Kerbs.json");
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(base+"/build/engine.wasm"))).exports;
const paint=fs.readFileSync(base+"/build/env/kerb06.bin");
const n=road.length;
assert.equal(n*4,paint.length);
new Float32Array(w.memory.buffer,w.track(),n*13).set(road.flat());
w.reset(L);
function crest(s){
 const t=survey.crest_knots;
 if(s<=t[0][0])return t[0][1];
 for(let i=1;i<t.length;i++){
    let [a,y]=t[i-1],[b,z]=t[i];
    if(s<=b)return y+(z-y)*(s-a)/(b-a);
 }
 return t.at(-1)[1];
}
let q=0,centre=0,shade=0,points=0;
let valid=0,approx=0,before=null;
let calibration=[];
for(const sign of [-1,1]){
 before=null;
 for(let k=0;k<32;k++){
   const count=w.build_sector(k,sign);
   const b=new Float32Array(w.memory.buffer,w.vertices(),129*7*15).slice();
   const ix=new Uint16Array(w.memory.buffer,w.indices(),count);
   assert(ix.every(i=>i<129*7));
   if(before)assert.deepEqual(b.slice(0,105),before);
   before=b.slice(-105);
   for(let j=0;j<128;j++){
     let row=k*128+j,ref=road[row],wid=ref[sign<0?9:10],s=row*L/n;
     let a=j*105;
     let code=paint.readInt16LE(row*4+(sign>0?2:0));
     if(wid>.006){
        if(code===-32768)approx++;else valid++;
     }
     for(let z=0;z<=6;z++){
        let p=a+15*z;
        assert(Math.abs(b[p+7]-s)<.0012);
        assert(Math.abs(Math.hypot(...b.slice(p+3,p+6))-1)<.00002);
        assert(Math.abs(b[p+14]-(code===-32768?(s+1.685)/4.72:code/256))<.00021);
        points++;
     }
     if(sign!==1||s<607||s>641||wid<.35)continue;
     for(let z=1;z<6;z++){
       let p=a+z*15;
       let lane=b[p+6];
       let h=w.deck(s,lane),bed=w.level(s,lane),lift=h-bed;
       q=Math.max(q,Math.abs(lift-crest(s)*Math.sin(z*Math.PI/6)));
       shade=Math.max(shade,Math.abs(b[p+1]-.006-h));
       if(z===3){
          centre=Math.max(centre,Math.abs(b[p+1]-.006-h));
          calibration.push([+s.toFixed(2),+(lift*1e3).toFixed(2)]);
       }
     }
   }
 }
}
assert(q<.00009&&centre<.00009);
assert(calibration.length>27);
assert(valid>420&&approx>100);
let intervals=0,cycles=0;
for(let f of study.records){
 if(!f.matched)continue;
 intervals++;
 let prev=null;
 for(let i=0;i<n;i++){
   let s=i*L/n;
   if(s<f.begin||s>f.end)continue;
   let code=paint.readInt16LE(i*4+(f.side>0?2:0));
   assert.notEqual(code,-32768);
   if(prev!==null){assert(code>prev);cycles=Math.max(cycles,(code-prev)/256);}
   prev=code;
 }
}
assert.equal(intervals,study.accepted);
assert(cycles<1.25);
const a=calibration.map(v=>v[1]);
let mm=x=>+(x*1000).toFixed(4);
const out={vertices:points,joins:62,calibrated_rows:valid,fallback_rows:approx,accepted:intervals,
 max_pair_cycles_per_row:cycles,gerlach_centres:calibration.length,min_rise_mm:Math.min(...a),max_rise_mm:Math.max(...a),
 max_height_law_difference_mm:mm(q),max_render_contact_centre_mm:mm(centre),max_render_contact_flank_mm:mm(shade)};
console.log(out);
if(process.argv.includes('--save'))fs.writeFileSync(base+"/docs/Bank06Checks.json",JSON.stringify({...out,crest_at_full_width_mm:calibration},null,1)+'\n');

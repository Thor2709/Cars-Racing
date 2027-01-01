// Verify the compiled 120 Hz game on a grid independent of the precomputed vertices.
// Compare the road heights, analytic derivatives, geometric normals and seams.
const fs=require('node:fs'),assert=require('node:assert/strict');
const {L,road}=require('../build/circuit.json'),fit=require('../docs/Bowl06Study.json');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(__dirname+'/../build/engine.wasm'))).exports;
new Float32Array(w.memory.buffer,w.track(),4096*13).set(road.flat());
w.reset(L);
function at(s){
 const f=s*4096/L,lo=Math.floor(f),hi=lo+1;
 return road[lo].map((y,j)=>y+(f-lo)*(road[hi][j]-y));
}
function baseline(q,x){
 let a=x/q[5];
 return [q[2]+q[3]*x+a*a*(q[6]+a*(q[7]+a*q[8])),q[3]+a/q[5]*(2*q[6]+a*(3*q[7]+4*a*q[8]))];
}
let gap=0,rate=0,edge=0,deriv=0,mix=0,grad=0,rows=0,extra=0;
for(const [s,d0,h,dh] of fit.probes){
 const q=at(s),x=q[5]*d0;
 const [y,g]=baseline(q,x);
 const a=w.level(s,x),b=w.tangent(s,x);
 gap=Math.max(gap,Math.abs(a-y-h));
 rate=Math.max(rate,Math.abs(b-g-dh/q[5]));
 if(Math.abs(d0)===1)edge=Math.max(edge,Math.abs(a-y));
 if(Math.abs(d0)<.99)deriv=Math.max(deriv,Math.abs((w.level(s,x+.015)-w.level(s,x-.015))/.03-b));
}
let faces=0;
for(let sec=5;sec<=6;sec++){
 const count=w.build_sector(sec,0),n=129*w.sector_pitch(sec,0);
 assert(count>0);
 const vertices=new Float32Array(w.memory.buffer,w.vertices(),n*15).slice();
 const indices=new Uint16Array(w.memory.buffer,w.indices(),count).slice();
 for(let i=0;i<n;i++){
   const p=15*i,s=vertices[p+7],x=vertices[p+6];
   if(!(s>728&&s<864))continue;
   mix=Math.max(mix,Math.abs(vertices[p+1]-w.level(s,x)));
   const g=w.tangent(s,x);
   const slope=Math.hypot(vertices[p+3],vertices[p+5])/vertices[p+4];
   grad=Math.max(grad,Math.abs(g)-slope);
   rows++;
 }
 for(let i=0;i<count;i+=3){
   const [a,b,c]=[0,1,2].map(j=>15*indices[i+j]);
   if(vertices[a+7]<728||vertices[a+7]>864)continue;
   const X=(vertices[a+6]+vertices[b+6]+vertices[c+6])/3;
   const S=(vertices[a+7]+vertices[b+7]+vertices[c+7])/3;
   const Y=(vertices[a+1]+vertices[b+1]+vertices[c+1])/3;
   extra=Math.max(extra,Math.abs(Y-w.level(S,X)));
   faces++;
 }
}
const kerb=[];
for(let sec=4;sec<=4;sec++){
 w.build_sector(sec,1);
 const a=new Float32Array(w.memory.buffer,w.vertices(),129*7*15).slice();
 for(let j=0;j<129*7;j++){
   const p=j*15,s=a[p+7],x=a[p+6];
   if(s>607&&s<641&&a[p+13]>.35)kerb.push(Math.abs(a[p+1]-.006-w.deck(s,x)));
 }
}
const mm=x=>+(1000*x).toFixed(6);
const out={probes:fit.probes.length,max_sample_error_mm:mm(gap),
    max_derivative_error:rate,max_edge_change_mm:mm(edge),finite_difference_error:deriv,
    mesh_vertices:rows,max_mesh_vertex_error_mm:mm(mix),max_normal_shortfall:grad,
    triangles:faces,max_centroid_error_mm:mm(extra),
    gerlach_vertices:kerb.length,max_kerb_to_deck_error_mm:mm(Math.max(...kerb))};
console.log(out);
assert(gap<.000028&&rate<.000019&&edge<.000024);
assert(deriv<.00022&&rows>7800&&faces>15000&&mix<.00003&&grad<.0001);
assert(extra<.003);
assert(kerb.length>160&&Math.max(...kerb)<.00004);
if(process.argv.includes('--save'))fs.writeFileSync(__dirname+'/../docs/Bowl06Checks.json',JSON.stringify(out,null,1)+'\n');

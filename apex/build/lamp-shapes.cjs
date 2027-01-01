// Measure the light sources on the road car GLBs. All input geometry is
// read after body, lens and end-panel fitting. Output dimensions are mm.
// A centre and half vector describe each piece of a bent light guide.
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const known=new Set(["Headlamps","Position","Full beam","Daylight","Fog lamp","Plate lamp","Brake","Tail and brake","Dual","Rear guides","Reverse"]);
const sideSign=(name)=>["Headlamps","Full beam","Position","Fog lamp","Daylight"].includes(name)?-1:1;
const sum=(a,f)=>a.reduce((s,p)=>s+f(p),0);
function group(id,name,points){
 const binned=new Map();
 for(const p of points){
   const [x,y]=p;
   // The two arms of the early Vantage's tail light and the high stop
   // on the centre line have to be resolved as independent lobes.
   let part=id===12&&name==="Brake"&&x<200?"centre":
            id===12&&name==="Rear guides"&&x<746?(y>806?"upper":"lower"):"main";
   if(!binned.has(part))binned.set(part,[]);
   binned.get(part).push(p);
 }
 const result=[];
 for(const [part,group] of binned){
  group.sort((a,b)=>a[0]-b[0]);
  const min=group[0][0],max=group[group.length-1][0],width=max-min;
  const count=width<218?1:Math.ceil(width/221);
  for(let i=0;i<count;i++){
    const q=group.filter(p=>Math.min(count-1,Math.floor(count*(p[0]-min)/Math.max(width,.01)))===i);
    if(!q.length)continue;
    const mass=sum(q,p=>p[3]);
    const axis=[0,1,2],centre=axis.map(j=>sum(q,p=>p[j]*p[3])/mass);
    const spread=axis.map(j=>sum(q,p=>(p[j]-centre[j])*(p[0]-centre[0])*p[3])/mass);
    const range=q.at(-1)[0]-q[0][0];
    const bar=range>=82&&['Brake','Daylight','Position','Reverse','Rear guides','Full beam','Tail and brake','Fog lamp'].includes(name);
    const a=bar?Math.min(.44*range,1.54*Math.sqrt(Math.max(0,spread[0]))):0;
    const half=spread.map(h=>a*h/Math.max(1.,spread[0]));
    const length=Math.hypot(...half);
    if(length>120)for(let j=0;j<3;j++)half[j]*=120/length;
    const hz=sideSign(name);
    assert(centre[2]*hz>1400);
    const offset=name==='Headlamps'?43:name==='Full beam'?37:name==='Plate lamp'?6:22;
    const turn=Math.atan2(-hz*half[2],Math.max(half[0],.1));
    centre[2]+=offset*Math.cos(turn)*hz;
    centre[0]+=offset*Math.sin(turn);
    const radius=Math.max(58,Math.min(186,52+.81*Math.sqrt(mass)));
    const sign=part==="centre"?2:1;
    result.push([name,...[...centre,...half,radius].map(Math.round),sign]);
  }
 }
 return result;
}
function fit(id,file){
 const data=fs.readFileSync(file);
 const n=data.readUInt32LE(12),d=JSON.parse(data.subarray(20,n+20)),bin=data.subarray(n+28);
 const seen=new Map(),sides={};
 function view(i,k){
   const a=d.accessors[i],v=d.bufferViews[a.bufferView],T={5126:Float32Array,5123:Uint16Array,5125:Uint32Array}[a.componentType];
   assert(T && !v.byteStride && !v.buffer);
   return new T(bin.buffer,bin.byteOffset+(v.byteOffset||0)+(a.byteOffset||0),k*a.count);
 }
 for(const node of d.nodes){
   if(node.mesh==null)continue;
   assert(!node.rotation&&!node.scale);
   for(const prim of d.meshes[node.mesh].primitives){
    const material=d.materials[prim.material];
    if(!material.emissiveFactor||!known.has(material.name))continue;
    const name=material.name;
    if(!seen.has(name)){seen.set(name,[]);sides[name]=[0,0]}
    const q=seen.get(name),f=view(prim.indices,1),v=view(prim.attributes.POSITION,3);
    const point=(k,j)=>(v[3*k+j]+(node.translation?.[j]||0))*1e3;
    for(let i=0;i<f.length;i+=3){
     const a=[0,1,2].map(j=>point(f[i],j));
     const u=a.map((x,j)=>point(f[i+1],j)-x),w=a.map((x,j)=>point(f[i+2],j)-x);
     const area=.5*Math.hypot(u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]);
     if(area<.00001)continue;
     const centre=a.map((x,j)=>x+(u[j]+w[j])/3);
     sides[name][+(centre[0]>=0)]+=area;
     if(centre[0]>=0)q.push([...centre,area]);
    }
   }
 }
 const fits=[];
 for(const [name,triangles] of seen){
  assert(triangles.length>0);
  const a=sides[name];
  assert(Math.abs(a[0]-a[1])/(a[0]+a[1])<.035,'Asymmetric lights '+id+' '+name);
  fits.push(...group(id,name,triangles));
 }
 assert(fits.length&&fits.length<=14,'Check lamp count '+id+' '+fits.length);
 assert(fits.every(f=>f.slice(1).every(Number.isFinite)));
 return fits;
}
function measure(folder){
 const rows=[];
 for(let i=8;i<8+require('./production.json').length;++i)rows.push(fit(i,path.join(folder,i+'.glb')));
 return rows;
}
if(require.main===module){
 const rows=measure(process.argv[2]||path.join(__dirname,'models'));
 const text="[\n"+rows.map(car=>" "+JSON.stringify(car)).join(",\n")+"\n]\n";
 fs.writeFileSync(process.argv[3]||path.join(__dirname,'lamp-shapes.json'),text);
 console.log('Segments, per mirrored side',rows.map(q=>q.length));
}
module.exports={measure};

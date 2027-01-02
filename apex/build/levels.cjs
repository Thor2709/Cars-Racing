// Generate small alternative index buffers against the original attributes, including paint
// coordinates and normals in the simplification cost. No use of these in the 360 inspector.
const fs=require('fs'),assert=require('node:assert/strict');
const {MeshoptEncoder:encoder,MeshoptDecoder:decoder,MeshoptSimplifier:reduce}=require('meshoptimizer');
// A small disconnected brake cell can vanish in a whole-mesh error metric.
function switched(id,m){
 return id>=8&&m.emissiveFactor!=null&&!["Ivory","Needle","Gauges","Halo"].includes(m.name);
}
function car(id,folder="models",secure=true,summary=null,sourceCounts=null){
 const f=fs.readFileSync(folder+'/'+id+'.glb'),a=f.readUInt32LE(12);
 const doc=JSON.parse(f.subarray(20,20+a)),bin=f.subarray(28+a);
 const out=[];
 const stats=[0,0,0];
 function view(index){
   const acc=doc.accessors[index],t=({5126:Float32Array,5123:Uint16Array,5125:Uint32Array})[acc.componentType],v=doc.bufferViews[acc.bufferView];
   return new t(bin.buffer,bin.byteOffset+v.byteOffset+(acc.byteOffset||0),acc.count*({VEC2:2,VEC3:3,SCALAR:1})[acc.type]);
 }
 for(let [m,mesh] of doc.meshes.entries())for(const [p,pr] of mesh.primitives.entries()){
    const material=doc.materials[pr.material],isLamp=switched(id,material);
    let mat=material.name;
    const v=view(pr.attributes.POSITION),uv=view(pr.attributes.TEXCOORD_0),normal=view(pr.attributes.NORMAL);
    const faces=Uint32Array.from(view(pr.indices));
    // The DB5 rear plate backing is a separate island at the very end of
    // the shell. Keep both close layers intact when switching distances.
    const layered=id===10 && doc.nodes.some(o=>o.mesh===m&&o.name==='Shell');
    const plate=layered && mat==='Gloss';
    const rearLimit=plate ? doc.accessors[pr.attributes.POSITION].max[2]-.14 : Infinity;
    const backing=[],rest=[];
    if(plate)for(let j=0;j<faces.length;j+=3){
      const [a,b,c]=faces.subarray(j,j+3);
      const end=[a,b,c].map(n=>v[3*n+2]>rearLimit);
      assert(end.every(x=>x===end[0]),'Review DB5 backing island');
      (end[0]?backing:rest).push(a,b,c);
    }
    if(plate)assert(backing.length>0&&rest.length>0);
    let paint=mat==="Pearl base and lacquer",lamp=/LED|Headlamp|brake|markers|Gaze|Equalizer/.test(mat);
    const region=reduce.getScale(v,3);
    let attr=new Float32Array(v.length/3*5);
    for(let j=0;j<v.length/3;j++){
      attr.set([normal[3*j],normal[3*j+1],normal[3*j+2],uv[2*j],uv[2*j+1]],j*5);
    }
    let sizes=[faces.length],results=[];
    let prev=faces;
    for(let i=0;i<2;i++){
      let ratio=paint?[.238,.071][i]:lamp?[.491,.207][i]:[.211,.078][i];
      // A reduced close mesh still uses the original author's distance
      // budgets. Applying the fractions twice would erase small details.
      let original=sourceCounts?.[m]?.[p]??faces.length;
      assert(original>=faces.length&&original%3===0);
      let count=Math.min(prev.length,3*Math.round(original/3*ratio));
      let error=(paint?[.011,.036]:[.021,.094])[i];
      const wt=paint?.121:.035,wN=paint?.037:.014;
      const leave=prev.length<147||mat==="Gaze"||secure&&isLamp||count===prev.length||(layered&&mat==='Art');
      const input=plate ? Uint32Array.from(rest) : prev;
      const [part,err]=leave?[input,0]:reduce.simplifyWithAttributes(input,v,3,attr,5,[wN,wN,wN,wt,wt],null,Math.max(3,count-backing.length),error,['Prune']);
      assert(err<=error+.01);
      const newidx=plate?Uint32Array.from([...part,...backing]):part;
      let ix=newidx.length&&newidx.length<=prev.length*.918?newidx:prev;
      if(plate&&ix!==prev){rest.length=0;for(const t of part)rest.push(t);}
      if(ix!==prev){
        let data=encoder.encodeIndexBuffer(ix,ix.length,4);
        let test=new Uint32Array(ix.length);
        decoder.decodeIndexBuffer(new Uint8Array(test.buffer),ix.length,4,data);
        for(let j=0;j<test.length;j+=3){
          assert(test[j]<v.length/3&&test[j+1]<v.length/3&&test[j+2]<v.length/3);
          let good=false;
          for(let k=0;k<3;k++)good||=test[j]===ix[j+k]&&test[j+1]===ix[j+(k+1)%3]&&test[j+2]===ix[j+(k+2)%3];
          assert(good);
        }
        out.push(Buffer.from(new Uint32Array([id,m,p,i,ix.length,data.length,faces.length,v.length/3]).buffer),data);
      }
      sizes.push(ix.length);
      prev=ix;
    }
    if(summary&&isLamp)summary.push({mesh:m,primitive:p,material:mat,triangles:sizes.map(n=>n/3)});
    for(let k=0;k<3;k++)stats[k]+=sizes[k]/3;
 }
 console.log('Vehicle',id,stats);
 return Buffer.concat(out);
}
const ready=Promise.all([encoder.ready,decoder.ready,reduce.ready]);
module.exports={ready,car,switched};
if(require.main===module)ready.then(()=>{
 let data=Buffer.concat(Array.from({length:8+require('./production.json').length},(_,j)=>car(j)));
 console.log('Bytes of index data',data.length);
 fs.writeFileSync('packed/distance.bin',data);
}).catch(e=>{console.error(e);process.exitCode=1;});


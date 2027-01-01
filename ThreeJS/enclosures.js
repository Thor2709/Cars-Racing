
// The two open spectator enclosures from the visitor map. Each location is barycentrically
// projected to the same triangulated terrain as the banks and the driving model.
import * as T from "three";
import people from "./env/ga.bin";
import flags from "./env/flags.json";
import {Builder} from "./construct";
import {ALLOY,FABRIC} from "./facades";
export function standingRoom(blocks,m,fans){
 const words=new Uint16Array(people.buffer,people.byteOffset,people.byteLength/2);
 let key=-1,seats=[];
 for(let i=0;i<words.length;i+=6){
   const next=words[i+4]>>8;
   if(next!==key){
     if(seats.length)fans.put(seats,"General admission · "+key);
     key=next;seats=[];
   }
   const angle=words[i+3]*Math.PI*2/65535;
   seats.push(words[i]*.025,words[i+1]*.001,words[i+2]*.025,(words[i+5]&255)/192,
              Math.cos(angle),Math.sin(angle),words[i+4]&255,(words[i+5]>>8)/182);
 }
 if(seats.length)fans.put(seats,"General admission · "+key);
 let groups=new Map();
 const V=T.Vector3;
 for(let [n,[x,y,z,dx,dz,h]] of flags.entries()){
   let i=Math.floor(x/116)+16*Math.floor(z/116);
   if(!groups.has(i))groups.set(i,new Builder(undefined,"Supporters' flags"));
   let b=groups.get(i);
   // A shared wind direction along the coast, with variations around each exposure.
   b.basis={base:new V(x,y,z),front:new V(.76+dx*.42,0,.234+dz*.31).normalize(),right:new V()};
   b.basis.right.crossVectors(b.basis.front,new V(0,1,0));
   b.box(0,h*.46,0,.022,h*1.126,.022,0xb6b9bb,ALLOY);
   let w=.859+.42*Math.abs(Math.sin(n*.991));
   const colors=n%3===0?[0x134689,0xffffff,0xbe1937]:[0xf66a0d,0xff8919,0xfb5811,0x151b36,0xf54e1d][n%5];
   if(Array.isArray(colors)){
     // Single deforming piece, so the seams stay together when it waves in the wind.
     b.side(0,w,h-w*.667,h,0,0xffffff,FABRIC,-1);
   }else b.side(0,w,h-w*.677,h,0,colors,FABRIC,0);
 }
 for(let b of groups.values())blocks.save(b,m,343,false);
}


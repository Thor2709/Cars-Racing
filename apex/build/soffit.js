// Survey stations of the east-facing cantilever. Its printed surface follows
// the metal, including the shallower pitch towards the track. No photo texture.
import * as T from 'three';
import {paint} from './paint';
import {Builder} from './construct';
import {ALLOY} from './facades';

export const cantilever=[[-20.71,20.46],[-17.10,21.16],[-13.41,21.85],[-8.9,22.45],[-4.7,22.88],[-.19,23.26],[3.92,23.461]];
const cols=13;
function canopy(){
 const blue='#122969',ecru='#fff6dc';
 return paint(2560,800,(c,w,h)=>{
  c.fillStyle=blue;
  c.fillRect(0,0,w,h);
  const f=c.createLinearGradient(0,0,0,h);
  for(const [x,t] of [[0,.33],[.05,.04],[.31,.01],[.71,.058],[.865,.18],[1,.543]])
    f.addColorStop(x,'rgba(1,7,24,'+t+')');
  c.fillStyle=f;c.fillRect(0,0,w,h);
  function word(text,x,y,dx,dy,font='bold 150px Arial,sans-serif',tint=ecru){
    c.save();c.font=font;c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle=tint;
    let met=c.measureText(text);
    c.translate(x,y);c.scale(dx/(met.actualBoundingBoxLeft+met.actualBoundingBoxRight),dy/(met.actualBoundingBoxAscent+met.actualBoundingBoxDescent));
    c.fillText(text,met.actualBoundingBoxLeft,met.actualBoundingBoxAscent);c.restore();
  }
  // A single broken outer ring with a descending tail and a separate round counter.
  c.fillStyle=ecru;c.strokeStyle=ecru;
  c.save();c.translate(933,342);c.scale(1.01,1.073);
  c.lineWidth=86;c.beginPath();
  c.arc(0,0,196,1.77,2*Math.PI+.659);
  c.lineTo(12,314);c.stroke();
  c.beginPath();c.arc(0,0,62,0,2*Math.PI);c.fill();c.restore();
  word('levi',1240,163,491,179);
  word('nine',1240,364,563,155);
  word('Your partner in',1242,556,379,56);
  word('software development',1242,618,548,56);
  c.save();c.translate(w-146,689);c.rotate(-Math.PI*.5);
  word('levi9.com',0,0,597,86);
  c.restore();
  c.fillStyle=ecru;c.fillRect(31,96,132,51);
  word('C I R C U I T',44,102,109,12,undefined,blue);
  word('ZANDVOORT',41,117,112,23,undefined,blue);
  c.fillStyle=ecru;c.fillRect(34,342,48,29);c.strokeStyle=ecru;c.lineWidth=2;c.strokeRect(34,342,125,29);
  word('TIG',38,346,40,21,undefined,blue);word('SPORTS',88,347,66,19);
  word('SPORT',37,564,119,34);word('VIBES',54,602,102,34);
  // The blue seams and ribs divide the printing too.
  for(let j=0;j<=cols;j++){
    const x=w*(.6+77.42*j/cols)/78.62;
    const g=c.createLinearGradient(x-10,0,x+10,0);
    for(const [k,v]of [[0,0],[.42,.18],[.5,.82],[.61,.39],[1,0]])
      g.addColorStop(k,'rgba(2,9,22,'+v+')');
    c.fillStyle=g;c.fillRect(x-10,0,20,h);
    c.fillStyle='#7182a1';c.fillRect(x+1.1,0,.94,h);
  }
 });
}
export function underside(group,basis,d,trim){
 const half=d.width*.5+.6;
 const b=new Builder(basis,'Main · printed soffit');
 const extent=x=>(x+20.71)/(3.92+20.71);
 for(let k=1;k<cantilever.length;k++){
   const [x,y]=cantilever[k-1],[u,v]=cantilever[k];
   const start=b.pt.length;
   b.slab(-half,half,x,u,y,v,0xfff9eb);
   for(let j=0;j<4;j++)b.pt[start+10*j+7]=extent(j<2?x:u);
   for(let i=0;i<=cols;i++){
     const s=d.width*(i/cols-.5);
     trim.beam([s,y-.086,x],[s,v-.086,u],.131,.178,0x112659,ALLOY);
     trim.beam([s,y-.178,x],[s,v-.178,u],.184,.019,0x677ba2,ALLOY);
     if(k===cantilever.length-1)trim.box(s,v-.106,u-.049,.287,.348,.19,0x245bae,ALLOY);
   }
 }
 const m=new T.MeshStandardMaterial({map:typeof document==='undefined'?null:canopy(),color:0xfffaed,side:T.DoubleSide,
   metalness:.18,roughness:.297,envMapIntensity:.57});
 m.name='Curved main stand soffit';
 group.save(b,m,866,false);
}

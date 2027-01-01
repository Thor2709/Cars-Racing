// Circuit dressing painted at run time, including the lettering on long banks of panels.
import * as T from "three";
import {paint} from "./paint";
export const swatches=["#26413a","#087536","#111d31","#ffd124","#ffd320","#172342","#0072bd","#df1821","#5241db","#12151e","#fe5412","#12352c","#00173c","#f4f3e6","#131719","#123b27","#075d32","#096c43","#074535","#147468"];
function star(c,x,y,d,n){
 c.beginPath();
 for(let i=0;i<2*n;i++){
   const t=i*Math.PI/n-Math.PI*.5,R=(i%2?.411:1)*d;
   c[i?"lineTo":"moveTo"](x+Math.cos(t)*R,y+Math.sin(t)*R);
 }
 c.closePath();c.fill();
}
function text(c,value,x,y,w,h,font="900 166px Arial",stroke=0){
 c.save();c.textAlign="center";c.textBaseline="alphabetic";c.font=font;
 let a=c.measureText(value);
 const X=a.actualBoundingBoxLeft+a.actualBoundingBoxRight||a.width;
 const Y=(a.actualBoundingBoxAscent+a.actualBoundingBoxDescent)||128;
 c.translate(x,y);c.scale(w/X,h/Y);
 const dy=(a.actualBoundingBoxAscent-a.actualBoundingBoxDescent)*.5;
 c.fillText(value,0,dy);
 if(stroke){c.lineWidth=stroke;c.strokeText(value,0,dy);}
 c.restore();
}
function badge(c,id){
 const fill=(color)=>c.fillStyle=color;
 const grad=stops=>{
   const g=c.createLinearGradient(0,0,1536,0);stops.forEach((v,i)=>g.addColorStop(i/(stops.length-1),v));return g;
 };
 fill(swatches[id]);c.fillRect(0,0,1536,256);
 fill("white");
 switch(id){
  case 1:
    c.fillStyle="#154092";c.beginPath();c.moveTo(1010,256);c.lineTo(1140,0);c.lineTo(1536,0);c.lineTo(1536,256);c.fill();
    fill("white");star(c,156,129,112,5);
    fill("#f31d24");star(c,156,129,100,5);
    fill("white");text(c,"Heineken",678,127,800,148,"bold 171px Georgia,serif");
    text(c,"0.0",1292,131,282,140,"bold 175px Georgia,serif");break;
  case 2:
    text(c,"#DutchGP",765,127,1050,141,"bold 174px Arial");break;
  case 3:
    fill("#cc1021");c.save();c.transform(1,0,-.52,1,77,0);
    c.strokeStyle="#cc1021";c.lineJoin="round";
    text(c,"DHL",758,128,754,145,"bold 180px Arial",15);
    for(let n=0;n<3;n++){c.fillRect(68,130+n*28,279,16);c.fillRect(1152,130+n*28,295,16);}
    fill("#ffd124");c.fillRect(0,113,1536,7);c.restore();break;
  case 4:
    c.fillStyle="#db111d";c.fillRect(347,41,671,46);
    c.fillRect(347,43,86,165);
    c.fillRect(952,48,86,31);star(c,1017,64,26,18);
    c.fillStyle="#ffd320";c.fillRect(433,58,521,12);
    c.fillStyle="#db111d";c.strokeStyle="#db111d";text(c,"IRELLI",838,158,717,99,"bold 190px Arial",10);break;
  case 5:
    c.fillStyle="#fcfcfe";star(c,287,128,110,14);c.beginPath();c.arc(287,128,64,0,2*Math.PI);c.fill();
    c.fillStyle=swatches[id];c.beginPath();c.arc(287,128,51,0,2*Math.PI);c.fill();
    fill("white");text(c,"MSC",288,130,80,34,"bold 172px Georgia,serif");
    text(c,"MSC",613,113,355,133,"167px Georgia,serif");
    text(c,"CRUISES",1103,128,573,97,"163px Georgia,serif");
    c.fillRect(438,193,365,5);break;
  case 6:
    fill(grad(["#48af43","#16ae90","#039fca","#0075cf"]));c.fillRect(0,0,1536,256);
    fill("white");text(c,"aramco",759,126,1198,151,"bold 169px Arial");break;
  case 7:
    text(c,"Lenovo",771,127,860,149,"bold 172px Arial");break;
  case 8:
    c.beginPath();c.arc(367,128,91,0,2*Math.PI);c.fill();fill(swatches[id]);text(c,"CM",366,129,114,51,"italic bold 165px Arial");
    fill("white");text(c,".com",895,134,800,133,"bold 170px Arial");break;
  case 9:
    fill("#ff510e");text(c,"CIRCUIT",327,126,428,109,"181px Race");
    fill("white");text(c,"ZANDVOORT",1009,127,840,121,"180px Race");break;
  case 10: 
    text(c,"DUTCH GRAND PRIX",764,129,1253,121,"180px Race");break;
  case 11:
    fill("#151c34");c.fillRect(0,0,1536,256);
    fill("#ffffff");star(c,513,129,111,16);c.beginPath();c.arc(513,129,70,0,Math.PI*2);c.fill();
    fill("#151c34");c.beginPath();c.arc(513,129,58,0,Math.PI*2);c.fill();
    fill("#fff");text(c,"MSC",513,129,112,42,"bold 145px Georgia,serif");
    text(c,"MSC",839,106,422,141,"164px Georgia,serif");
    text(c,"C R U I S E S",839,210,381,32,"bold 121px Arial");break;
  case 12:
    // Dark hoardings by the Slotemaker terrace, with the blue cloud repeated
    // at each joint. Badge and line height measured in the reverse direction.
    fill("#172139");c.fillRect(0,0,1536,256);
    fill("#1578ae");
    for(let [x,y,r] of [[206,111,57],[276,82,58],[343,92,65],[399,123,67],[344,165,58],[263,160,63],[194,152,46]]){
       c.beginPath();c.arc(x,y,r,0,6.28318531);c.fill();
    }
    fill("#fff");
    text(c,"salesforce",310,128,242,44,"bold italic 129px Arial");
    text(c,"salesforce",949,127,908,160,"bold 172px Arial");break;
  case 13:
    fill("#ed4212");text(c,"CIRCUIT",327,123,423,98,"180px Race");fill("#161824");
    text(c,"ZANDVOORT",996,127,819,117,"181px Race");break;
  case 14:
    fill("#f04b1d");text(c,"PIT",502,127,217,125,"181px Race");
    fill("white");text(c,"LANE",943,127,547,125,"181px Race");break;
  case 16:
    fill("#d0f4d7");text(c,"WHEN YOU DRIVE NEVER DRINK",768,129,1450,117,"184px Race");break;
  case 17:
    c.fillStyle=grad(["#087038","#09773d","#0b733e","#094b7a","#123e92"]);
    c.fillRect(0,0,1536,256);
    fill("#f4fff5");text(c,"Heineken",461,128,820,174,"bold 184px Georgia,serif");
    fill("#fff");star(c,1001,129,116,5);fill("#f62639");star(c,1001,129,101,5);
    fill("#dddfff");c.fillRect(1110,117,92,35);text(c,"0.0",1357,129,265,157,"bold 171px Georgia,serif");break;
  case 18:
    fill("#f7d55b");
    for(let s of [317,1219]){
      text(c,"ROLEX",s,166,497,84,"bold 192px Georgia,serif");
      for(let j=-2;j<=2;j++){
        let x=s+37*j,y=38+7*Math.abs(j);
        c.beginPath();c.moveTo(s+24*j-12,106);c.lineTo(x,y);c.lineTo(s+24*j+12,106);c.fill();
        c.beginPath();c.arc(x,y,8,0,Math.PI*2);c.fill();
      }
      c.fillRect(s-58,107,116,8);
    }
    // Compensate for a wider clock panel than the atlas cell.
    c.save();c.translate(768,127);c.scale(1.657,1);
    for(let [rad,col] of [[117,"#9d7325"],[113,"#ecd27b"],[105,"#f1efe1"]]){
     fill(col);c.beginPath();c.arc(0,0,rad,0,Math.PI*2);c.fill();
    }
    fill("#33362e");
    for(let j=0;j<60;j++){c.fillRect(j%5?-1:-3,-100,j%5?2:6,j%5?6:19);c.rotate(Math.PI/30);}
    c.rotate(-.963);c.fillRect(-4,-61,8,76);c.rotate(2.008);c.fillRect(-3,-87,6,97);
    c.restore();break;
  case 19:
    text(c,"PIT    EXIT",765,127,948,149,"188px Race");
    c.beginPath();c.moveTo(1336,56);c.lineTo(1474,128);c.lineTo(1336,200);c.fill();break;
  case 15:
    text(c,"#DutchGP",760,128,1037,153,"bold 175px Arial");break;
 }
}
let ready;
export async function signage(){
 if(!ready)ready=(async()=>{
   await Promise.all([document.fonts.load("32px Race"),document.fonts.load("20px B")]);
   const tex=paint(1536,200*20,(c)=>{
    c.scale(1,200/256);
    for(let i=0;i<20;i++){c.save();c.translate(0,i*256);badge(c,i);c.restore();}
   });
   tex.name="Circuit graphics";
   tex.wrapS=T.RepeatWrapping;
   return tex;
 })();
 return ready;
}
export const sampleInk=`
 uniform sampler2D fascia;
 vec3 lettering(float index,vec2 guide){
   // Gradients follow the continuous panel coordinate across the repeat, even at a logo boundary.
   vec2 uv=vec2(guide.x,1.-(index+1.-clamp(guide.y,.019,.981))/20.);
   return texture2D(fascia,uv).rgb;
 }
 // The green and blue panels alternate along a continuous strip in the GP photos.
 vec3 alternateInk(vec2 p){
   vec3 sourceInk=lettering(6.,p);
   float typeCoverage=clamp((min(sourceInk.r,sourceInk.b)-.017)/.973,.0,1.);
   float greenBlue=mod(floor(p.x),2.);
   vec3 panelColour=mix(vec3(.009,.179,.032),vec3(.006,.144,.387),greenBlue);
   return mix(panelColour,vec3(.99,.995,.964),typeCoverage);
 }
`;

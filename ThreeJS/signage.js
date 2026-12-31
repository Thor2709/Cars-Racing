// Circuit dressing painted at run time, including the lettering on long banks of panels.
import * as T from "three";
import {paint} from "./paint";
export const swatches=["#26413a","#087536","#111d31","#ffd124","#ffd320","#172342","#0072bd","#df1821","#5241db","#12151e","#fe5412","#12352c","#00173c","#f4f3e6","#131719","#123b27","#efefed"];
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
    fill("#d20825");c.save();c.transform(1,0,-.46,1,78,0);
    text(c,"DHL",758,128,710,151,"bold 180px Arial",12);
    for(let n=0;n<3;n++){c.fillRect(101,127+n*32,308,21);c.fillRect(1101,127+n*32,320,21);}
    fill("#ffd124");c.fillRect(0,114,1536,8);c.restore();break;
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
    fill("white");text(c,"aramco",759,126,968,130,"bold 169px Arial");break;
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
    text(c,"ZANDVOORT",763,129,950,115,"181px Race");break;
  case 12:
    text(c,"A   P   E   X      R   U   N",763,129,1024,92,"181px Race");break;
  case 13:
    fill("#ed4212");text(c,"CIRCUIT",327,123,423,98,"180px Race");fill("#161824");
    text(c,"ZANDVOORT",996,127,819,117,"181px Race");break;
  case 14:
    fill("#f04b1d");text(c,"PIT",502,127,217,125,"181px Race");
    fill("white");text(c,"LANE",943,127,547,125,"181px Race");break;
  case 15:
    text(c,"#DutchGP",760,128,1037,153,"bold 175px Arial");break;
 }
}
let ready;
export async function signage(){
 if(!ready)ready=(async()=>{
   await Promise.all([document.fonts.load("32px Race"),document.fonts.load("20px B")]);
   const tex=paint(1536,256*16,(c)=>{
    for(let i=0;i<16;i++){c.save();c.translate(0,i*256);badge(c,i);c.restore();}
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
   vec2 uv=vec2(guide.x,1.-(index+1.-clamp(guide.y,.019,.981))/16.);
   return texture2D(fascia,uv).rgb;
 }
`;


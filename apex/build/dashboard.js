import * as T from 'three';
import {road,L,turns} from './coords';

// Race display on the new Vantage and G11. Use the same 4,096 stations
// as the physics engine, including the start behind the timing line.
export function dashboard(body,id){
 if(id!==13&&id!==14)return null;
 let face;
 body.traverse(m=>{ if(m.isMesh&&m.material.name==="Driver display")face=m; });
 if(!face)return null;
 const canvas=document.createElement("canvas");
 canvas.width=760;canvas.height=id===14?304:354;
 const g=canvas.getContext("2d"),h=canvas.height;
 const color=id===13?"#d1e879":"#70caff";
 const texture=new T.CanvasTexture(canvas);
 texture.anisotropy=4;texture.flipY=false;texture.colorSpace=T.SRGBColorSpace;
 face.material.dispose();
 face.material=new T.MeshBasicMaterial({map:texture,side:T.DoubleSide,toneMapped:false});
 const xs=road.map(p=>p[0]),ys=road.map(p=>p[1]);
 const left=Math.min(...xs),top=Math.min(...ys),w=Math.max(...xs)-left,span=Math.max(...ys)-top;
 const scale=Math.min(327/w,(h-62)/span);
 const point=([x,y])=>[195+(x-left-w*.5)*scale,(y-top-span*.5)*scale+h*.5];
 const coord=road.map(point);
 const course=new Path2D();
 coord.forEach(([x,y],j)=>{if(!j)course.moveTo(x,y);else if(j%6===0)course.lineTo(x,y);});
 course.closePath();
 const circle=(c,r,x,y)=>{g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fillStyle=c;g.fill();};
 const put=(s,c,px,x,y,bold=true)=>{
   g.fillStyle=c;g.font=(bold?"bold ":"")+px+"px sans-serif";g.fillText(s,x,y,730-x);
 };
 let previous=-1;
 function frame(time,speed,gear,s,imperial=false){
   // Limit display refresh only. Mechanical needles follow every frame.
   const frame=Math.floor(time*24);
   if(previous===frame)return;
   previous=frame;
   const shade=g.createLinearGradient(0,0,0,h);
   shade.addColorStop(0,"#19232d");shade.addColorStop(1,"#081017");
   g.fillStyle=shade;g.fillRect(0,0,760,h);
   g.lineCap=g.lineJoin="round";g.strokeStyle="#687580";g.lineWidth=13;g.stroke(course);
   g.strokeStyle="#c9d2d6";g.lineWidth=5;g.stroke(course);
   const distance=(s%L+L)%L;
   const i=Math.floor(coord.length*distance/L);
   circle("#070f1b",18,...coord[i]);circle(color,11.8,...coord[i]);
   g.fillStyle="#42505b";g.fillRect(389,27,2,h-54);
   put("Z A N D V O O R T",color,25,426,52);
   const next=turns.find(([entry])=>entry>distance)||turns[0];
   const value=Math.round(speed*(imperial?2.236936:3.6));
   put(value,"#ffffff",89,423,h*.51);
   put(imperial?"MPH":"KM/H","#c0c9d2",21,429,h*.51+31);
   put(gear===-1?"R":gear===0?"N":gear,color,86,655,h*.51);
   put("GEAR","#c0c9d2",21,644,h*.51+31);
   put(next[1],"#e2e5ec",34,426,h-53);
   put(Math.round((next[0]-distance+L)%L)+" m","#9caebd",26,426,h-19,false);
   texture.needsUpdate=true;
 }
 frame(0,0,0,0);
 return frame;
}

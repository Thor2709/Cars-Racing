import {production, specs, cards} from "./cars";
const $=id=>document.getElementById(id);
const compact=n=>(+n.toFixed(1)).toLocaleString("en-US");
const info=[
 "A low tuner with a high rear wing and a purple underbody glow. Hold Shift to use nitrous.",
 "A bank of moving subwoofers and a live equalizer sit under the rear window. Try the rear view at night.",
 "The top of the ladder wing is best seen from above. Check the green lights along the sills at dawn.",
 "The supercharger linkage opens under throttle. Select Revving in the side view to see the exhaust flare.",
 "Use the side view for the lightning graphic, then switch to a close-up to check the printed sponsors.",
 "Use the spoiler control in the inspector. The wing also extends as road speed builds.",
 "Switch between whitewalls, red wheels, racing livery and the pit headset in the inspector.",
 "The long nose and high rear wing give this stock car its distinctive silhouette. Check the side view for the decals.",
 "The 1988 AOR transaxle. Switch on the lights in the inspector to raise both headlamp pods.",
 "The upright-headlamp European 930 with the factory power kit. The period four-speed car is modelled here.",
 "The 4.0-litre straight-six with a five-speed ZF gearbox, wire wheels and a Silver Birch finish.",
 "Early V540 specification. The period engine outputs and kerb weight are estimates for this variant.",
 "The original 4.3-litre V8 with the manual six-speed gearbox and optional 19-inch wheels.",
 "The current standard Vantage uses the updated 680 PS rating. The earlier launch car was rated at 665 PS.",
 "Short-wheelbase G11 with the M Sport package. DIN weight is shown. The equivalent EU value is 1,900 kg.",
 "Magic Blue V70 R with the five-speed automatic and 350 Nm turbo five. The listed mass is Volvo’s minimum across the range.",
 "The Australian VF Series II Commodore SS V Redline Sportwagon uses a 6.2-litre LS3 and a six-speed automatic."
];
const categories=[["Tuners",0],["Racers",4],["Classics",8],["Modern",12],["Wagons",15]];
const groupId=id=>categories.findLastIndex(([,first])=>first<=id);
const next=id=>categories[(groupId(id)+1)%categories.length];
export function instruments(w,getId,select,menu){
 const dialog=$("dataSheet"),slider=$("revs"),groups=$("groups");
 const tabs=categories.map(([label,first])=>{
    const b=document.createElement("button");
    b.textContent=label;
    b.onclick=()=>select(first);groups.insertBefore(b,$("switch"));
    return b;
 });
 function selected(id){
    tabs.forEach((b,i)=>b.setAttribute("aria-pressed",String(i===groupId(id))));
    $("dataButton").title="View "+specs[id][0]+" specifications · D";
    if(dialog.open)populate();
 }
 const canvas=$("curve"),g=canvas.getContext("2d");
 function plot(){
    const id=getId(),c=production[id-8];
    if(!c)return;
    const max=Number(slider.max),rpm=+slider.value,min=Number(slider.min);
    const nm=w.full_load(id,rpm);
    const kw=nm*rpm*Math.PI/30000;
    $("tacho").textContent=compact(rpm)+" rpm";
    $("newtons").textContent=compact(nm)+" Nm";
    $("power").textContent=compact(kw)+" kW";
    const point=r=>86+942*(r-min)/(max-min);
    g.clearRect(0,0,1114,255);
    g.font='24px B,sans-serif';
    g.textAlign="left";g.textBaseline="middle";
    for(let j=0;j<=4;j++){
      const y=218-48*j;
      g.fillStyle="#ffffff28";g.fillRect(86,y,942,1.6);
      g.textAlign="right";g.fillStyle="#ffa275";g.fillText(String(Math.round(c.kW*j/4)),72,y);
      g.textAlign="left";g.fillStyle="#75dcca";g.fillText(String(Math.round(c.torqueNm*j/4)),1040,y);
    }
    const marks=[min,max];
    for(let r=Math.ceil((min+320)/1000)*1000;r<max-330;r+=1000)marks.push(r);
    for(const r of marks){
      const x=point(r);
      g.fillStyle="#ffffff16";g.fillRect(x,26,1.5,192);
      g.textAlign="center";g.fillStyle="#bac5d5";g.fillText(String(r),x,240);
    }
    const curve=(tint,fn)=>{
      g.strokeStyle=tint;g.lineWidth=4.7;
      g.beginPath();
      for(let j=0;j<=300;j++){
        const r=min+(max-min)*j/300;
        const y=218-192*fn(r,w.full_load(id,r));
        g.lineTo(point(r),y);
      }
      g.stroke();
      g.beginPath();g.arc(point(rpm),218-192*fn(rpm,nm),7.5,0,Math.PI*2);
      g.fillStyle=tint;g.fill();
    };
    g.fillStyle="#ffffff88";g.fillRect(point(rpm)-1.25,12,2.5,207);
    curve("#ffa275",(r,t)=>r*t*Math.PI/(30000*c.kW));
    curve("#75dcca",(r,t)=>t/c.torqueNm);
 }
 function populate(){
   const id=getId(),c=production[id-8];
   const [name,,accent,kind,power,weight]=specs[id];
   $("series").textContent=c?c.make+"   /   "+c.model:"Apex Run   /   "+ordinals[id>>2];
   $("dataTitle").textContent=name.toUpperCase();
   $("dataImage").src=cards[id];
   $("dataImage").alt=name;
   $("history").textContent=info[id];
   dialog.style.setProperty("--accent",accent);
   const fields=$("dataValues");fields.replaceChildren();
   function line(label,value){
     const dt=document.createElement("dt"),dd=document.createElement("dd");
     dt.textContent=label;dd.textContent=value;fields.append(dt,dd);
   }
   $("dyno").hidden=!c;$("balance").hidden=!c;
   if(!c){
     line("Format",kind);line("Power",power);line("Mass",weight);
     line("Power to mass",Math.round(parseInt(power)*1000/parseFloat(weight.replace(",","")))+" kW/t");
     line("Nitrous",id<4?"Equipped":"—");
     $("basis").textContent="The film cars use game-specific performance estimates.";
     return;
   }
   line("Rated power",power+"  /  "+Math.round(c.kW/.745699872)+" hp  ·  "+compact(c.kW)+" kW");
   line("Power peak",compact(c.powerRPM)+" rpm");
   const range=compact(c.peakFrom)+(c.peakFrom===c.peakTo?"":"–"+compact(c.peakTo));
   line("Torque",compact(c.torqueNm)+" Nm at "+range+" rpm");
   line("Mass",weight+" "+c.weightUnit);
   line("Power to mass",compact(c.kW*1000/c.weight)+" kW/t");
   line("Transmission",c.gearbox+"  ·  "+c.drivetrain);
   line("Paint",c.paint);
   $("frontLoad").style.width=c.front+"%";
   $("frontAxle").textContent="Front "+compact(c.front)+"%";
   $("rearAxle").textContent=compact(100-c.front)+"% rear";
   $("loadNote").textContent="Static balance  ·  "+c.balanceSource;
   $("basis").textContent="Full load in the simulation. The curve between published peaks is estimated.";
   slider.min=c.idle;slider.max=c.limiter;slider.step=1;slider.value=c.powerRPM;plot();
 }
 function show(){
   if(!menu())return;
   populate();dialog.showModal();$("closeData").focus();
 }
 function close(){dialog.close();}
 $("dataButton").onclick=show;
 $("closeData").onclick=close;
 $("dataPrev").onclick=()=>select(getId()-1);
 $("dataNext").onclick=()=>select(getId()+1);
 slider.oninput=plot;
 canvas.onpointerdown=e=>{
   canvas.setPointerCapture(e.pointerId);
   pick(e);
 };
 canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId))pick(e);};
 function pick(e){
   const b=canvas.getBoundingClientRect(),f=((e.clientX-b.left)/b.width*1114-86)/942;
   slider.value=+slider.min+f*(slider.max-slider.min);plot();
 }
 dialog.addEventListener('click',e=>{
   const r=dialog.getBoundingClientRect();
   if(e.target===dialog&&(e.clientX<r.left||e.clientY<r.top||e.clientX>r.right||e.clientY>r.bottom))close();
 });
 dialog.addEventListener("keydown",e=>{
   if(e.target===slider)return;
   if(["ArrowRight","ArrowLeft"].includes(e.code)){
      e.preventDefault();select(getId()+(e.code==="ArrowRight"?1:-1));
   }
 });
 return {show,close,selected,groupId,next,get open(){return dialog.open}};
}

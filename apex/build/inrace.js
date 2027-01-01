// The WebAssembly instance is the source of lap order, splits, tyre forces,
// steering angles, temperatures and interventions. HUD units are presentation.
const $=id=>document.getElementById(id);
export const fmt=t=>{
 const ms=Math.round(t*1000);
 return Math.floor(ms/60000)+":"+String(Math.floor(ms/1000)%60).padStart(2,"0")+"."+String(ms%1000).padStart(3,"0");
};
export function instrumentsInRace(w,state,drives,specs){
 const rows=(id,n)=>Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w[id]()+4*n*i,n));
 const wind=new Float32Array(w.memory.buffer,w.wind_data(),w.wind_stride());
 const lift=new Float32Array(w.memory.buffer,w.aero_data(),4),airflow=new Float32Array(w.memory.buffer,w.flow_data(),8);
 const patches=rows("patch_data",64),score=rows("score_data",8),sectors=rows("timing",4);
 const stride=w.corner_stride();
 const nr=w.thermal_stride(),thermal=new Float32Array(w.memory.buffer,w.thermal_data(),4*nr);
 const er=w.energy_stride(),tr=w.trace_stride();
 const work=new Float32Array(w.memory.buffer,w.energy_data(),4*er);
 const sh=w.shock_stride(),legs=new Float32Array(w.memory.buffer,w.shock_data(),sh*4);
 const surface=new Float32Array(w.memory.buffer,w.trace_data(),4*tr);
 const corner=new Float32Array(w.memory.buffer,w.corner_data(),4*stride);
 const terrain=new Float32Array(w.memory.buffer,w.surface_data(),32);
 const units=["FL","FR","RL","RR"].map(name=>{
    const v=document.createElement("div");v.title=name;$("tyres").append(v);return v;
 });
 let blink=0,info=0,previous=-1;
 const two=t=>String(t).padStart(2,"0");
 function announce(text){
    $("cameraName").textContent=text;
    $("cameraName").style.opacity=1;blink=performance.now()+1450;
 }
 const lamp=(id,enabled,lit)=>{
   $(id).classList.toggle("on",lit);$(id).classList.toggle("off",!enabled);
 };
 function update(prefs,id,time,auto,step,gas){
    const v=state[0],d=drives[0],p=patches[0],history=score[0],card=sectors[0];
    const factor=prefs.imperial?2.236936:3.6;
    const label=prefs.imperial?" mph":" km/h";
    const done=history[0];
    const lap=Math.min(prefs.laps,done+1);
    $("lapNow").textContent="Lap "+two(lap)+" / "+two(prefs.laps);
    $("speed").textContent=Math.round(Math.hypot(v[2],v[3])*factor);
    $("gear").textContent=v[15]===-1?"R":v[15];
    const slow=prefs.hints&&!auto&&v[2]>w.advisory()+2;
    $("mode").style.color=slow?"#ffa168":"white";
    $("mode").textContent=auto?"Auto on":slow?"Brake · "+Math.round(w.advisory()*factor)+label:"Manual";
    $("drive").setAttribute("aria-pressed",String(auto));
    if(blink&&performance.now()>blink){$("cameraName").style.opacity=0;blink=0;}
    $("splits").hidden=!prefs.splits;
    if(prefs.splits){
      const delta=time-history[1];
      if(done&&previous!==done)announce("Lap "+done+"  ·  "+fmt(history[2]));
      $("lastTime").textContent="Lap    "+fmt(Math.max(0,delta));
      $("bestTime").textContent=history[3]?"Best   "+fmt(history[3]):"";
      $("sectorTime").textContent=card[1]?"S2   "+fmt(card[1]):card[0]?"S1   "+fmt(card[0]):card[3]?"Trap   "+Math.round(card[3]*factor/3.6)+label:"";
    }
    previous=done;
    if(!prefs.telemetry)return;
    $("gasBar").style.width=(100*Math.min(1,auto?d[0]:gas))+"%";
    $("brakeBar").style.width=(100*v[14])+"%";
    let abs=false,tc=false;
    for(let i=0;i<4;i++){abs||=p[i*16+10]>.015;tc||=p[i*16+11]>.01;}
    lamp("absLamp",auto||prefs.abs,abs);
    lamp("tcLamp",auto||prefs.tc,tc);
    const esp=w.stability_brake(0)>.002;
    lamp("scLamp",auto||prefs.esp,esp);
    if(performance.now()<info&&step!==0)return;
    info=performance.now()+120;
    units.forEach((el,i)=>{
       const n=i*stride,q=i*16,wetDepth=terrain[8*i],wear=corner[n+8],stroke=1000*(v[18+i]+d[12+i]);
       const pressure=corner[n+1],disc=corner[n+3],fade=corner[n+5];
       const slip=p[q+5],usage=p[q+12],grit=corner[n+9],grooves=terrain[8*i+2];
       const load=p[q+8]*.001,temperature=d[20+i];
       const percentage=f=>Math.round(f*100)+"%";
       const warn="#ff7547",ok="#85e0a1",cold="#78ceff",neutral="#c5d8e9";
       const down=lift[2]+lift[3];
       const name=prefs.channel===11?["Wind","Yaw",wind[5]<-0.5?"Push":"Drag",down<-0.5?"Lift":"Load"][i]:el.title;
       let a,b,c;
       switch (prefs.channel) {
        case 1:
         a=Math.round(pressure);b="kPa  "+Math.round(corner[n])+"°";
         c=pressure>w.reference_pressure(id,i)+70?warn:pressure<w.reference_pressure(id,i)+10?cold:ok;
         break;
        case 2:
         a=Math.round(disc)+"°";b=corner[n+6].toFixed(1)+" MPa";
         c=fade<.97?warn:disc>360?"#ffb177":neutral;
         break;
        case 3:
         a=percentage(usage);b="Slip "+percentage(slip);
         c=usage>.96?warn:usage>.81?"#ffbf64":ok;
         break;
        case 4:
         a=(stroke>0?"+":"")+Math.round(stroke);b="mm";
         c=Math.abs(stroke)>65?warn:stroke<0?cold:ok;
         break;
        case 5:
         a=grooves.toFixed(1);b="mm tread";
         c=wear>.79?warn:grit>.18?"#ffbf64":ok;
         break;
        case 6:
         a=wetDepth.toFixed(2);b="mm film";
         c=wetDepth>.85?cold:neutral;
         break;
        case 7:
         a=Math.round(work[i*er+3])+" Nm";b=(work[i*er+2]*.001).toFixed(1)+" kN";
         c=fade<.97?warn:work[i*er+3]>100?ok:neutral;
         break;
        case 8:
         a=work[i*er+5].toFixed(1)+" J";b=(work[i*er+7]*.001).toFixed(1)+" kW";
         c=work[i*er+7]>10000?warn:work[i*er+6]<0?cold:neutral;
         break;
        case 12:{
         const j=i*nr;
         a=Math.round(thermal[j+1])+"°";
         b="L "+Math.round(thermal[j])+"  R "+Math.round(thermal[j+2]);
         c=Math.max(thermal[j],thermal[j+1],thermal[j+2])>108?warn:thermal[j+5]<48?cold:ok;
         break;
        }
        case 13:
         a=Math.round(thermal[i*nr+4])+"°";
         b="Gas "+Math.round(thermal[i*nr+3])+"°";
         c=thermal[i*nr+3]>92?warn:thermal[i*nr+3]<40?cold:ok;
         break;
        case 14:{
         const heat=thermal[i*nr+7];
         a=(heat*.001).toFixed(1)+" kW";
         b=surface[i*tr+3].toFixed(1)+"°C";
         c=heat>8000?warn:heat<0?cold:neutral;
         break;
        }
        case 11:{
         const N=n=>Math.round(n)+" N";
         a=[Math.hypot(wind[0],wind[1]).toFixed(1), (airflow[3]*180/Math.PI).toFixed(1)+"°", N(Math.abs(wind[5])),N(Math.abs(down))][i];
         b=["m/s",Math.round(airflow[1])+" Nm", "Side "+N(airflow[0]), (lift[2]<-0.5?"F lift ":"F load ")+N(Math.abs(lift[2]))][i];
         c=i===0?cold:i===1&&Math.abs(airflow[3])>.20?warn:i===3?ok:neutral;
         break;
        }
        case 10:
         a=legs[i*sh+7].toFixed(1)+"°";
         b=legs[i*sh+2].toFixed(2)+" m/s";
         c=legs[i*sh+7]>97?warn:legs[i*sh+2]<0?cold:ok;
         break;
        case 9:
         a=surface[i*tr+3].toFixed(1)+"°";
         b=wetDepth>0?percentage(surface[i*tr])+" clear":surface[i*tr+1].toFixed(2)+" g/m²";
         c=surface[i*tr+2]>.06?warn:surface[i*tr]>.18?cold:neutral;
         break;
        default:
         a=Math.round(temperature)+"°";b=load.toFixed(1)+" kN";
         c=temperature<48?cold:temperature>108?warn:ok;
       }
       el.style.setProperty("--c",c);
       el.textContent=name+" "+a+"\n"+b;
    });
 }
 function board(grid,laps,ended){
   const tbody=$("standings");
   tbody.replaceChildren();tbody.hidden=false;
   const order=grid.map((id,i)=>({i,id,rank:w.rank_of(i)})).sort((a,b)=>a.rank-b.rank);
   for(const {id,i,rank} of order){
     const r=document.createElement("div");r.className="resultRow"+(i===0?" current":"");
     const results=[rank,specs[id][0],state[i][16]?fmt(state[i][16]):"Lap "+Math.min(laps,score[i][0]+1)];
     for(const item of results){const el=document.createElement("span");el.textContent=item;r.append(el);}
     tbody.append(r);
   }
   if(ended&&score[0][3])return "Best lap "+fmt(score[0][3])+"  ·  "+laps+(laps===1?" lap":" laps");
   return "";
 }
 return {patches,score,sectors,update,announce,board};
}
// Standard Mapping on Xbox-compatible and DualShock-style controllers.
export function gamepad(prefs,buttons,onAction){
 let pad;
 try{pad=Array.from(navigator.getGamepads?.()||[]).find(v=>v?.connected&&v.mapping==="standard");}catch{}
 if(!pad){buttons.fill(false);return null;}
 const b=pad.buttons;
 const x=pad.axes[0]||0,dead=prefs.dead/100;
 const steer=Math.sign(x)*Math.max(0,Math.abs(x)-dead)/(1-dead);
 for(const [i,key] of [[9,"pause"],[3,"camera"],[2,"recover"],[8,"auto"]]){
    if(b[i]?.pressed&&!buttons[i])onAction(key);
    buttons[i]=!!b[i]?.pressed;
 }
 return {steer,gas:b[7]?.value||0,stop:b[6]?.value||0,boost:+!!b[0]?.pressed,hand:!!b[1]?.pressed,
   reverse:!!b[4]?.pressed,back:!!b[5]?.pressed,look:Math.abs(pad.axes[2])>.14?pad.axes[2]*2.5:0};
}

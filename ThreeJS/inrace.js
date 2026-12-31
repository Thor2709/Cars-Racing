// The WebAssembly instance is the source of lap order, splits, tyre forces,
// steering angles, temperatures and interventions. HUD units are presentation.
const $=id=>document.getElementById(id);
export const fmt=t=>{
 const ms=Math.round(t*1000);
 return Math.floor(ms/60000)+":"+String(Math.floor(ms/1000)%60).padStart(2,"0")+"."+String(ms%1000).padStart(3,"0");
};
export function instrumentsInRace(w,state,drives,specs){
 const rows=(id,n)=>Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w[id]()+4*n*i,n));
 const patches=rows("patch_data",64),score=rows("score_data",8),sectors=rows("timing",4);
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
       const temp=Math.round(d[20+i]),load=p[i*16+8]/1000;
       el.style.setProperty("--c",temp<48?"#6bbfff":temp>108?"#ff7547":"#85e0a1");
       el.textContent=el.title+"   "+temp+"°\n"+load.toFixed(1)+" kN";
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

import {validateCameras} from "./views";
import * as T from "three";
import {indicator} from "./lamps";
import {engineSound} from "./engine-sound";
import {applySurface,conditions,updateSurface} from "./surface";
import {setup,pace,wheelPages} from "./setup";
import {chase,angles} from "./chase";
import {instrumentsInRace,fmt,gamepad} from "./inrace";
import {reflectionsOnCircuit} from "./reflection";
import {widerShadows} from "./shadow";
import {optics,broadcast} from "./optics";
import {contact} from "./contact";
import {atmosphere,hours} from "./daylight";
import {lightBank,connectHeaders} from "./rig";
import {demoWear} from "./scrub";
import {stargaze} from "./stargaze";
import {inspection} from "./inspection";
import { specs, cards, production } from "./cars";
import {garage} from "./garage";
import {instruments} from "./instruments";
import { world, frame, L, road, V, groundModel } from "./world";
import wasm from "./engine.wasm";
import { skies } from "./daylight";
const $ = (id) => document.getElementById(id);
async function run() {
  const w = (await WebAssembly.instantiate(wasm)).instance.exports;
  new Float32Array(w.memory.buffer, w.track(), 4096 * 13).set(road.flat());
  groundModel(w);
  connectHeaders(w);
  const state = Array.from(
    { length: 8 },
    (_, i) => new Float32Array(w.memory.buffer, w.states() + 136 * i, 34),
  );
  const residue=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.residue()+16*i,4));
  const air=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.aero_data()+16*i,4));
  const drives=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.drive_data()+96*i,24));
  if(specs.length!==w.catalogue_len())throw Error("Game catalogue mismatch");
  const power=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.power_data()+32*i,8));
  const renderer = new T.WebGLRenderer({
    canvas: $("scene"),
    antialias: true,
    alpha: true,
    powerPreference: "high-performance",
  });
  const scene = new T.Scene(),
    cam = new T.PerspectiveCamera(53, 1, 0.072, 4720);
  const grounds=new T.Group();scene.add(grounds);
  const stationTV=broadcast();
  const skyTask=skies(),courseTask=(async()=>{w.reset(L);return await world(grounds,w,stationTV)})();
  const weather=atmosphere(renderer,scene,await skyTask),output=optics(renderer,stationTV),emit=lightBank(scene);
  let hour=0,dark=0,high=true;
  const keys={};
  const reviewMode=new URLSearchParams(location.search).has('review');
  // The review camera may prepare every model on the GPU. This option
  // affects scene allocation only. Networking finished in the launcher.
  const eager=reviewMode&&!location.search.includes("stream");
  let dirty = true;
  let chosen = 0,
    mode = "menu",
    auto = false,
    view = 0,
    paused = false,
    time = 0,
    count = 0,
    acc = 0,
    anim = 0,
    last = performance.now(),
    sound = false,
    audio;
  validateCameras(w.catalogue_len());
  const camera=chase(w),driveHUD=instrumentsInRace(w,state,drives,specs);
  const padState=new Array(20).fill(false);
  let cameraDt=0,lookBack=false,look=0,gas=0,stop=0,steer=0,boost=0,hand=false,reversing=false;
  let adaptive=1,frameSeconds=0,frameCount=0,framesShown=0;
  const settings=setup(w,{
    vehicle:()=>chosen,racing:()=>mode==="race",before(){releaseControls();},after(){dirty=true;last=performance.now();},
    changed(key,val){
      if(key==="time")setHour(val);
      if(mode==="menu"&&["surface","frontKpa","rearKpa","preparation","startingWear"].includes(key))applySurface(w,prefs);
      if(key==="lamps")inspect.lights=val-1;
      if(key==="audio"&&sound!==val)toggleSound();
      if(key==="angle")view=val;
      if(key==="render"||key==="quality"){
         adaptive=1;high=prefs.quality!==2;resize();
      }
      dirty=true;
    }
  });
  const {prefs}=settings;
  const trackSwitch=()=>{
    if(mode==="menu"&&!staging)settings.set("surface",(prefs.surface+1)%conditions.length);
  };
  $("surface").onclick=trackSwitch;
  function cycleWheel(hide=true){
    if(mode!=="race")return;
    if(!prefs.telemetry)settings.set("telemetry",true);
    else if(hide&&prefs.channel+1===wheelPages.length){
      settings.set("channel",0);
      settings.set("telemetry",false);
    }else settings.set("channel",(prefs.channel+1)%wheelPages.length);
    if(prefs.telemetry)driveHUD.announce(wheelPages[prefs.channel]);
  }
  $("wheelPage").onclick=e=>{e.currentTarget.blur();cycleWheel(false)};
  high=prefs.quality!==2;
  if(reviewMode&&location.search.includes("quick")){prefs.quality=2;high=false;}
  const m = $("map").getContext("2d");
  const inspect=inspection(()=>dirty=true,id=>select(id),v=>settings.set("lamps",v+1));
  inspect.lights=prefs.lamps-1;
  const setHour=(h,temporary=false)=>{hour=h;if(!temporary)prefs.time=h;for(const el of document.querySelectorAll(".clock")){el.textContent=hours[hour];el.title=hours[hour]+" • Switch to "+hours[(hour+1)%hours.length]+" (T)"};dirty=true;};
  const clock=()=>settings.set("time",(hour+1)%hours.length);
  const lens=stargaze(()=>dirty=true,()=>hour,h=>setHour(h,true));
  const beams=$("roadLights");
  let beamState="";
  function showLamps(driver){
    const index=inspect.lights+1;
    const active=driver.amp.y>0?(driver.full?"high":"low"):"idle";
    const next=index+"-"+active+"-"+driver.fog;
    if(beamState===next)return;
    beamState=next;
    beams.dataset.mode=index;beams.dataset.on=active;beams.dataset.fog=driver.fog;
    beams.title=indicator[index]+(index===0&&active==="low"?" · Low beam":"")+
       (driver.fog?" · Fog lamps":"")+" · Switch to "+indicator[(index+1)%4]+" (L)";
    beams.setAttribute("aria-label",beams.title);
  }
  function switchLamps(){
    inspect.lamp();
    if(mode==="race")driveHUD.announce(indicator[inspect.lights+1]);
  }
  beams.onclick=switchLamps;
  $("nightView").onclick=lens.enter;
  document.querySelectorAll(".clock").forEach(el=>el.onclick=clock);
  setHour(prefs.time);
  function graphics(){settings.set("quality",(prefs.quality+1)%3);}
  $("graphics").onclick=graphics;
  specs.forEach((car,i)=>{
    const btn=document.createElement("button"),pic=new Image(),span=document.createElement("span");
    btn.className="card";pic.src=cards[i];pic.alt="";
    span.textContent=specs[i][0];btn.append(pic,span);btn.onclick=()=>select(i);$("cars").append(btn);
  });
  w.reset(L);
  const updateWorld=await courseTask;
  applySurface(w,prefs);
  const cast=contact(scene);
  const shades=widerShadows(renderer,grounds,weather);
  const mirrors=reflectionsOnCircuit(renderer,scene,grounds);
  const garageManager=garage(scene,shades,mirrors,()=>dirty=true,eager);
  const {fleet}=garageManager;
  const group=instruments(w,()=>chosen,select,()=>mode==="menu");
  if(eager)await Promise.all(specs.map((_,i)=>garageManager.ready(i)));
  else await garageManager.ready(0);
  let mixed=false,staging=null,grid=[];
  function refreshGrid(){
    w.use_mixed(+mixed);
    grid=Array.from({length:8},(_,i)=>w.grid_id(chosen,i));
    $("mixed").textContent=mixed?"Mixed grid":chosen<8?"Film grid":"Road grid";
    $("mixed").setAttribute("aria-pressed",String(mixed));
    $("mixed").title="Change grid • "+grid.map(i=>specs[i][0]).join(" · ");
  }
  $("mixed").onclick=()=>{mixed=!mixed;refreshGrid();};
  function resize() {
    renderer.shadowMap.enabled=high;
    dirty = true;
    const raw=Math.min(high?1.55:1.0,(high?2250:1340)/Math.max(innerHeight,innerWidth),devicePixelRatio);
    renderer.setPixelRatio(Math.max(.26,raw*prefs.render*.01*adaptive));
    renderer.setSize(innerWidth, innerHeight, false);
    cam.aspect = innerWidth / innerHeight;
    cam.updateProjectionMatrix();
  }
  resize();
  addEventListener("resize", resize);
  function draw(){
    output(scene,cam,dark,high,mode==="race");
    garageManager.finish(mode==="race"||staging?grid:[chosen]);
  }
  function select(id) {
    dirty = true;
    chosen = (id + specs.length) % specs.length;
    garageManager.focus(chosen);
    refreshGrid();
    group.selected(chosen);
    let [name, _, accent, kind, power, weight] = specs[chosen];
    $("name").textContent = name.toUpperCase();
    $("details").textContent = kind + "   ·   " + power + "   ·   " + weight;
    $("spec").style.borderColor = accent;
    Array.from($("cars").children).forEach((el, i) =>
      el.setAttribute("aria-pressed", i === chosen),
    );
    Array.from($("cars").children).forEach(
      (el, i) => (el.hidden = group.groupId(i) !== group.groupId(chosen)),
    );
    $("switch").title="Next group · "+group.next(chosen)[0];
    w.reset(L);applySurface(w,prefs);
    state[0][0] = -40;
    state[0][1] = -2.13;
    anim = 0;
    inspect.commit(chosen);
  }
  function position(emptyTrack = false) {
    if(mode==="race")updateSurface(w);
    for(const car of fleet)if(car)car.root.visible=false;
    if(lens.open){
      let f=frame(3830),p=f.p;
      lens.pose(cam,f);
      dark=weather(hour,p,cam,false);
      shades.update(p,hour,high);
      emit([],p,anim,dark);cast([],dark);
      updateWorld(cam,p,high,dark,anim,"menu",0);
      return;
    }
    const visible=[];
    for (let i = 0; i < 8; i++) {
      const car=fleet[grid[i]];
      if(!car)continue;
      const {root,body,wheels}=car,a=state[i],d=drives[i];
      root.visible=mode==="race" || i===0;
      if(!root.visible)continue;
      if(car.outfit)car.outfit(inspect.wardrobe);
      const f=frame(a[0],a[1]);
      root.position.copy(f.at(a[1],.003));
      root.quaternion.copy(f.quat);
      root.rotateY(-a[4]);
      const pivot=w.pitch_pivot(car.id);
      body.position.y=-a[11]+pivot*(1-Math.cos(a[10]));
      body.position.z=-pivot*Math.sin(a[10]);
      body.rotation.z=a[9];
      body.rotation.x=a[10];
      wheels.forEach(({wh,rotor,f,x,y},j)=>{
        const k=[0,2,1,3][j];
        const steer=f<0?driveHUD.patches[i][16*k+9]:0,stroke=a[18+k]+d[12+k];
        // Steering first in world space. Incline the hub in its own
        // plane and spin the rotor within the complete wheel transform.
        wh.rotation.y=-steer;
        wh.rotation.z=w.inclination(car.id,k,a[9],stroke,steer,d[15]-d[14]);
        wh.position.x=x+w.lateral_shift(car.id,k,a[9],stroke);
        wh.position.y=y+d[12+k];
        rotor.rotation.x=-a[30+k];
      });
      root.matrixWorldNeedsUpdate=true;
      root.updateMatrixWorld();
      visible.push(car);
    }
    const a = state[0],
      f = frame(a[0],a[1]),
      p = f.at(a[1]);
    cam.up.set(0,1,0);
    cam.clearViewOffset();
    if(inspect.open)inspect.pose(cam,f,chosen,cam.aspect,a[1]);
    else if (mode === "menu") {
      let narrow = cam.aspect <= 1;
      let phi = 0.66,
        dist = narrow ? 9.8 : 9.35;
      cam.fov = narrow
        ? Math.min(99, 40 / cam.aspect)
        : Math.max(28, 57 / cam.aspect);
      cam.position.copy(
        f.at(a[1] + Math.sin(phi) * dist, 1.52, Math.cos(phi) * dist),
      );
      cam.lookAt(f.at(a[1], chosen === 2 ? 1.13 : chosen === 1 ? 0.9 : 0.78));
      cam.setViewOffset(
        innerWidth,
        innerHeight,
        narrow ? 0 : -innerWidth * 0.162,
        narrow ? -innerHeight * 0.035 : 0,
        innerWidth,
        innerHeight,
      );
    } else {
      camera.pose(cam,a,f,chosen,view,cameraDt,prefs,lookBack,look,fleet[chosen]);
    }
    cam.updateProjectionMatrix();
    dark=weather(hour,p,cam,mode==="menu");
    shades.update(p,hour,high);
    const t=mode==="menu"?anim:time;
    visible.forEach((car,i)=>{
       const distance=cam.position.distanceTo(car.root.position);
       car.root.visible=distance<(high?350:240)&&(!state[i][16]||time-state[i][16]<3.38);
       if(!car.root.visible)return;
       let lod=mode==="menu"||(i===0&&high)?0:distance>(high?44:24)?2:distance>(high?11.5:6.5)?1:0;
       car.lod(lod);
       if(car.seat?.update){
         const race=mode==="race",v=state[i];
         const output=power[i]?.[0]||production[car.id-8].idle;
         const rpm=race?output:production[car.id-8].idle+(inspect.demo===1?2400+920*Math.sin(5.*t):0);
         if(car.display&&(i===0||distance<12))car.display(t,Math.hypot(v[2],v[3]),race?v[15]:0,v[0],prefs.imperial);
         car.seat.update(i===0&&race&&view===6&&!lookBack,race?v[6]:0,
                         race?Math.hypot(v[2],v[3]):0,rpm,dark);
       }
       car.driver.update(cam,t,dark,state[i],drives[i],mode==="menu",inspect.demo,distance<90,i===0?inspect.lights:-1,mode==='menu'?inspect.expression:0,mode==='menu'?inspect.travel**2*(3-2*inspect.travel):air[i][0],mode==="menu"?demoWear(inspect.wear):residue[i],i===0&&prefs.fog);
       if(!i)showLamps(car.driver);
    });
    updateWorld(cam,p,high,dark,t,mode,count);
    // Keep a stationary probe free of the player's own lighting and tyre shadow.
    if(high){emit([],p,t,dark);cast([],dark);}
    // Only empty-track camera tests can skip the offscreen cubemap.
    // The probe is sampled by cars, which are absent in those frames.
    if(!(reviewMode && emptyTrack===true))mirrors.update(f,p,a[1],high,hour,mode==='menu',fleet);
    const lit=visible.filter(c=>c.root.visible);
    emit(lit,p,t,dark);cast(lit,dark);
  }
  function place() {
    return w.rank();
  }
  function hud() {
    const a = state[0];
    $("pos").textContent = "P" + place() + " / 8";
    $("time").textContent = fmt(time);
    $("center").textContent =
      count > 0 ? Math.ceil(count) : time < 0.72 ? "GO" : "";
    driveHUD.update(prefs,chosen,time,auto,framesShown,gas);
    $("nitrous").hidden=chosen>=4;
    document.querySelector('[data-k="ShiftLeft"]').hidden=chosen>=4;
    $("shaft").hidden=chosen<8;
    if(chosen>=8){
      const [rpm,kw,torque,boost,front]=power[0];
      const c=production[chosen-8];
      $("shaft").textContent=Math.round(rpm||c.idle)+" rpm   ·   "+Math.round(kw)+" kW   ·   "+Math.round(torque)+" Nm";
      $("split").hidden=!c.nominalSplit;
      $("split").textContent="Drive "+Math.round(front*100)+" / "+Math.round((1-front)*100);
    }else $("split").hidden=true;
    $("tank").style.width=(100*drives[0][1])+"%";
    $("nitrous").classList.toggle("active",drives[0][2]>.05);

    $("rpm").style.width = Math.min(a[17] * 100, 100) + "%";
    $("tyre").textContent =
      "Tyres " +
      Math.round(a[12]) +
      "°C   ·   " +
      Math.round(100 * a[13]) +
      "% load";
    $("drive").style.background = auto ? "#f4601d" : "#1b2636";
    if(!prefs.map)return;
    m.clearRect(0, 0, 530, 455);
    m.beginPath();
    const xy = ([x, z]) => [x * 0.47 - 80, z * 0.47 - 218];
    for (let i = 0; i < 4096; i += 6) m.lineTo(...xy(road[i]));
    m.closePath();
    m.lineWidth = 13;
    m.strokeStyle = "#0c111b88";
    m.stroke();
    m.lineWidth = 6;
    m.strokeStyle = "#fffe";
    m.stroke();
    for (let i = 7; i >= 0; i--) {
      let p = frame(state[i][0]).p;
      m.fillStyle = i ? "#232a39" : "#ff6216";
      m.beginPath();
      m.arc(...xy([p.x, p.z]), i ? 9 : 13, 0, 7);
      m.fill();
      m.lineWidth = 3;
      m.stroke();
    }
  }
  function soundIcon() {
    $("sound").innerHTML =
      '<svg viewBox="0 0 24 24"><path d="M4 9h4l5-5v16l-5-5H4z"/><path d="' +
      (sound ? "M16 8q4 4 0 8m3-11q6 7 0 14" : "M16 9l6 6m0-6-6 6") +
      '"/></svg>';
  }
  function toggleSound() {
    sound = !sound;
    prefs.audio=sound;
    soundIcon();
    try{
      if(sound&&!audio)audio=engineSound(undefined,w,mute);
      if(sound)audio.ctx.resume().catch(mute);else audio?.mute();
    }catch{mute();}
    function mute(){
      audio?.mute();
      if(audio)audio.ctx.close().catch(()=>{});audio=undefined;
      sound=prefs.audio=false;soundIcon();settings.update();
      driveHUD.announce("Audio unavailable");
    }
  }
  function updateAudio(){
    audio?.update(sound&&!paused&&mode==="race"&&!settings.open,prefs,chosen,view,lookBack);
  }
  async function race(ai) {
    if(staging)return;
    if(group.open)group.close();
    if(grid.some(id=>!fleet[id])){
      const job=staging=new AbortController();
      const panel=$("gridLoad");
      panel.hidden=false;
      const count=n=>$("gridProgress").textContent="Preparing grid   "+n+" / 8";
      count(0);
      $("abortRace").textContent="Cancel";
      const cancel=()=>{
        job.abort();staging=null;panel.hidden=true;dirty=true;
      };
      $("abortRace").onclick=cancel;
      try{
        await garageManager.prepare(grid,count,job.signal);
        if(job.signal.aborted)return;
        staging=null;panel.hidden=true;
      }catch(e){
        if(!job.signal.aborted){
          console.warn(e.message);
          $("gridProgress").textContent="A car could not load. Try starting again.";
          $("abortRace").textContent="Back to grid";
        }
        return;
      }
    }
    if(lens.open)lens.leave();
    if(inspect.open)inspect.leave();
    releaseControls();
    auto = ai;
    view = prefs.angle;
    camera.reset();frameSeconds=frameCount=framesShown=0;
    mode = "race";
    $("fps").textContent="";
    document.activeElement.blur();
    count = 3;
    time = acc = 0;
    paused = false;
    w.distance_laps(prefs.laps,pace[prefs.strength]);
    w.reset(L);applySurface(w,prefs);w.grid_readings(chosen);last=performance.now();
    $("menu").hidden = $("overlay").hidden = true;
    $("hud").hidden = false;
    hud();
  }
  function home() {
    paused = false;
    $("fps").textContent="";
    mode="menu";releaseControls();adaptive=1;high=prefs.quality!==2;resize();
    $("menu").hidden = false;
    $("overlay").hidden = $("hud").hidden = true;
    select(chosen);
  }
  function modal(end = false) {
    if(paused)return;
    paused = true;audio?.mute();
    $("overlay").hidden = false;
    $("heading").textContent = end
      ? "FINISH   /   P" + place()
      : mode === "menu"
        ? "CONTROLS"
        : "PAUSED";
    releaseControls();
    $("standings").hidden=mode==="menu";
    const tip=mode==="race"?driveHUD.board(grid,prefs.laps,end):"";
    $("desc").innerHTML=end
        ?specs[chosen][0]+"   ·   "+fmt(state[0][16])+"<br>"+tip
        :mode==="race"?"Lap "+Math.min(prefs.laps,driveHUD.score[0][0]+1)+" / "+prefs.laps+"   ·   "+fmt(time)
        :"WASD or arrows   ·   Steer, accelerate and brake<br>Q   Reverse   ·   E   Handbrake   ·   Shift   Boost<br>F   Recover   ·   Space   Auto driver<br>C   Camera   ·   Hold V   Look back<br>T   Time   ·   L   Lights   ·   M   Audio   ·   O   Settings<br>I   Inspect   ·   N   Sky   ·   D   Specifications<br>X   Grid type   ·   G   Graphics<br>R   Restart   ·   Esc   Pause<br><br>Controller   ·   Left stick to steer, triggers for throttle and brake, A to boost, B for handbrake, Y to change view, X to recover. Hold LB to reverse or RB to look back.";
    $("rescue").hidden=$("restartBtn").hidden=mode==="menu"||end;
    $("resume").textContent = end
      ? "RACE AGAIN"
      : mode === "menu"
        ? "CLOSE"
        : "RESUME";
    $("resume").onclick = () => {
      paused = false;
      $("overlay").hidden = true;
      last=performance.now();
      if (end) race(auto);
    };
    $("return").hidden = mode === "menu";
  }
  $("help").onclick = () => modal();
  $("watch").onclick = () => race(true);
  $("rescue").onclick = ()=>{recover();$("resume").click();};
  $("restartBtn").onclick=()=>race(auto);
  function recover(){
    if(mode!=="race"||state[0][16])return;
    w.recover_player();camera.reset();auto=false;releaseControls();driveHUD.announce("Back on track");
  }
  function nextView(){
    view=(view+1)%angles.length;driveHUD.announce(angles[view]);
  }
  function changeAuto(){auto=!auto;releaseControls();driveHUD.announce(auto?"Auto on":"Manual control");}
  function releaseControls(){
     swipe=null;setAxis(0);
     for(const k in keys)keys[k]=0;
     gas=stop=steer=look=boost=0;hand=lookBack=reversing=false;
     w.control_device(0,0);w.handbrake(0);
  }
  $("start").onclick = () => race(false);
  $("drive").onclick = changeAuto;
  $("pause").onclick = () => modal();
  $("camera").onclick = nextView;
  $("return").onclick = home;
  $("sound").onclick = toggleSound;
  soundIcon();
  $("full").onclick = () =>
    document.fullscreenElement
      ? document.exitFullscreen()
      : document.documentElement.requestFullscreen();
  addEventListener("keydown", (e) => {
    if (e.repeat) return;
    let k = e.code;
    if(staging){if(k==="Escape")$("abortRace").click();return;}
    if(group.open||settings.open||e.altKey||e.ctrlKey||e.metaKey)return;
    if(!paused)keys[k]=1;
    if(mode==="race"&&!paused&&["KeyW","KeyS","KeyA","KeyD","KeyQ","KeyE","ArrowUp","ArrowDown","ArrowLeft","ArrowRight"].includes(k))auto=false;
    if (
      [
        "Space",
        "Enter",
        "ArrowUp",
        "ArrowDown",
        "ArrowLeft",
        "ArrowRight",
      ].includes(k)
    )
      e.preventDefault();
    if (paused) {
      if (k === "KeyO"){settings.show();return;}
      if (k === "Escape" || k === "Enter") $("resume").click();
      return;
    }
    if (lens.open){lens.key(k,e);return;}
    if(k==="KeyN"&&mode==="menu"&&!inspect.open){lens.enter();return;}
    if (k==="KeyO"&&!inspect.open){settings.show();return;}
    if (k==="KeyT"&&!e.repeat)clock();
    if (k==="KeyG")graphics();
    if (k==="KeyL"&&!e.repeat)switchLamps();
    if (k === "KeyM") toggleSound();
    if (k === "Enter" && document.activeElement.tagName === "BUTTON" && mode==="menu" && document.activeElement.matches(":focus-visible")) {
      document.activeElement.click();
      return;
    }
    if(inspect.open){
      if(k==="ArrowLeft"||k==="ArrowRight")select(chosen+(k==="ArrowLeft"?-1:1));
      if(k==="KeyH")inspect.toggle();
      if(k==="Space")inspect.effects();
      if(k==="Escape"||k==="KeyI")inspect.leave();
      if(k.startsWith("Digit"))document.querySelector('[data-view="'+(Number(k.at(-1))-1)+'"]')?.click();
      return;
    }
    if (mode === "menu") {
      if(k==="KeyI")inspect.enter();
      if(k==="KeyB"&&!e.repeat)trackSwitch();
      if(k==="KeyD"&&!e.ctrlKey&&!e.metaKey)group.show();
      if(k==="KeyX")$("mixed").click();
      if (k === "ArrowLeft" || k === "ArrowRight")
        select(chosen + (k === "ArrowLeft" ? -1 : 1));
      if (k === "Enter" || k === "Space") race(k === "Space");
    } else {
      if (k === "Escape" || k === "KeyP") modal();
      if(k==="KeyC")nextView();
      if(k==="KeyY"&&!e.repeat)cycleWheel();
      if(k==="KeyF")recover();
      if(k==="Space")changeAuto();
      if (k === "KeyR") race(auto);
    }
  });
  addEventListener("keyup", (e) => (keys[e.code] = 0));
  document.addEventListener("visibilitychange",()=>{if(document.hidden&&mode==="race"&&!paused)modal();});
  addEventListener("blur", () => {
    for (let k in keys) keys[k] = 0;
    if (mode === "race" && !paused && !settings.open) modal();
  });
  const pad=$("steerPad");
  let swipe=null,axis=0;
  function setAxis(x){
    const v=Math.min(1,Math.max(-1,x));
    axis=Math.sign(v)*Math.max(0,Math.abs(v)-.05)/.95;
    pad.style.setProperty("--thumb",(50+35*axis).toFixed(2)+"%");
    pad.setAttribute("aria-valuenow",Math.round(axis*100));
  }
  function dragAxis(e){
    if(e.pointerId!==swipe)return;
    const rect=pad.getBoundingClientRect();
    setAxis((e.clientX-rect.x-.5*rect.width)/(.4*rect.width));
    if(axis!==0)auto=false;
  }
  pad.onpointerdown=e=>{
    if(swipe!==null||mode!=="race"||paused)return;
    swipe=e.pointerId;
    pad.setPointerCapture(e.pointerId);dragAxis(e);
  };
  pad.onpointermove=dragAxis;
  pad.onpointerup=pad.onlostpointercapture=pad.onpointercancel=e=>{
    if(swipe===e.pointerId){swipe=null;setAxis(0);}
  };
  for (let btn of document.querySelectorAll("[data-k]")) {
    btn.onpointerdown = (e) => {
      btn.setPointerCapture(e.pointerId);
      keys[btn.dataset.k] = 1;
      if(btn.dataset.k!=="ShiftLeft")auto=false;
    };
    btn.onpointerup=btn.onpointercancel=btn.onlostpointercapture=()=>keys[btn.dataset.k]=0;
  }
  $("switch").onclick = () => select(group.next(chosen)[1]);
  select(0);
  function controller(){
    const pad=gamepad(prefs,padState,key=>{
      if(key==="pause"){
        if(paused)$("resume").click();else modal();
      }else if(!paused){
        if(key==="camera")nextView();
        if(key==="recover")recover();
        if(key==="auto")changeAuto();
      }
    });
    if(paused)return;
    const digital=(keys.KeyD||keys.ArrowRight||0)-(keys.KeyA||keys.ArrowLeft||0);
    const analog=!digital&&(swipe!==null||!!pad);
    steer=digital||(swipe!==null?axis:pad?.steer||0);
    reversing=!!(keys.KeyQ||pad?.reverse);
    hand=!!(keys.KeyE||pad?.hand);
    gas=reversing?1:Math.max(keys.KeyW||keys.ArrowUp||0,pad?.gas||0);
    stop=Math.max(keys.KeyS||keys.ArrowDown||0,pad?.stop||0);
    boost=keys.ShiftLeft||keys.ShiftRight||pad?.boost||0;
    lookBack=!!(keys.KeyV||pad?.back||reversing);
    look=pad?.look||0;
    if(auto&&(Math.abs(steer)>.02||gas>.035||stop>.035||hand||reversing))auto=false;
    w.control_device(+analog,+reversing);
    w.handbrake(+hand);
  }
  function monitor(dt){
    // Adapt after consecutive frames, ignoring stalls during shader creation.
    if(dt<=0)return;
    if(dt>.6&&framesShown>3&&prefs.quality===0&&high){high=false;adaptive=.78;resize();}
    frameSeconds+=Math.min(.6,dt);frameCount++;framesShown++;
    if(frameSeconds<.75||frameCount<6)return;
    const rate=frameCount/frameSeconds;
    $("fps").textContent=Math.round(rate)+" fps   ·   "+renderer.domElement.width+" × "+renderer.domElement.height;
    frameCount=frameSeconds=0;
    if(prefs.quality!==0)return;
    const target=[30,45,60][prefs.rate];
    const was=adaptive;
    if(rate<target*.79){
       if(high&&(adaptive<=.78||rate<target*.42)){
         high=false;adaptive=1;resize();return;
       }
       adaptive=Math.max(.56,adaptive-.14);
    }else if(rate>target*.978)adaptive=Math.min(1,adaptive+.055);
    if(was!==adaptive)resize();
  }
  function step(now) {
    if(globalThis.__apexWindow && !globalThis.__apexWindow()){
      if(audio?.ctx)audio.ctx.close().catch(()=>{});
      renderer.dispose();
      return;
    }
    const elapsed = Math.max(0, (now - last) / 1000),
      dt = Math.min(elapsed, 0.25);
    last = now;
    if(mode==="race"&&!settings.open)controller();
    if (!paused&&!group.open&&!settings.open) {
      cameraDt=dt;
      anim += dt;
      if(mode==="menu"&&chosen===5&&inspect.slide(dt))dirty=true;
      if (mode === "race") {
        monitor(elapsed);
        const green=Math.max(0,dt-Math.max(count,0));
        count -= dt;
        if (count <= 0) {
          acc += green;
          while (acc >= 1 / 120) {
            time=w.tick(gas,stop,steer,+auto,chosen,boost);
            acc -= 1 / 120;
            if (state[0][16]) {
              modal(true);
              break;
            }
          }
        }
        hud();
      }
      if (dirty || mode !== "menu" || (!lens.open&&fleet[chosen]?.driver.moving) || (inspect.open&&(chosen===1||chosen===3||inspect.demo))) {
        position();
        draw();
        dirty = false;
      }
    }
    updateAudio();
    requestAnimationFrame(step);
  }
  if(new URLSearchParams(location.search).has('review')){
    window.review={
      cam,scene,fleet,renderer,w,drives,air,state,power,residue,inspect,lens,select,position,render:draw,group,garageManager,
      driveHUD,settings,prefs,camera,modal,hud,nextView,controller,
      get auto(){return auto},get view(){return view},get paused(){return paused},
      get audio(){return audio},get inputs(){return {steer,gas,stop,hand,boost,reversing,lookBack,look}},
      get grid(){return grid.slice()},
      get hour(){return hour},set hour(i){setHour(i);},
      race,home,step,clock,get mode(){return mode},get chosen(){return chosen},
      set dt(v){anim=v;dirty=true;},set speed(v){time=v;if(v>0)count=0},set view(v){view=v},set high(v){high=v;resize()},
      get time(){return time},get count(){return count},
      updateWorld,get light(){return dark},weather,cast,emit,road,frame,L
    };
  }
  step(performance.now());
  $("load").hidden = true;
}
run().catch((e) => {
  $("load").textContent = "Unable to start · " + e;
  console.error(e);
});

import * as T from "three";
import {reflectionsOnCircuit} from "./reflection";
import {widerShadows} from "./shadow";
import {optics,broadcast} from "./optics";
import {contact} from "./contact";
import {atmosphere,hours} from "./daylight";
import {lightBank} from "./rig";
import {demoWear} from "./scrub";
import {stargaze} from "./stargaze";
import {inspection} from "./inspection";
import { car, specs, cards } from "./cars";
import { world, frame, L, road, V, groundModel } from "./world";
import wasm from "./engine.wasm";
import { skies } from "./daylight";
const $ = (id) => document.getElementById(id);
async function run() {
  const w = (await WebAssembly.instantiate(wasm)).instance.exports;
  new Float32Array(w.memory.buffer, w.track(), 4096 * 13).set(road.flat());
  groundModel(w);
  const state = Array.from(
    { length: 8 },
    (_, i) => new Float32Array(w.memory.buffer, w.states() + 136 * i, 34),
  );
  const residue=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.residue()+16*i,4));
  const air=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.aero_data()+16*i,4));
  const drives=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.drive_data()+96*i,24));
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
  const fleet = await Promise.all(specs.map((v, i) => car(i))),
    keys = {};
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
  const m = $("map").getContext("2d");
  const inspect=inspection(()=>dirty=true,id=>select(id));
  const setHour=h=>{hour=h;for(const el of document.querySelectorAll(".clock")){el.textContent=hours[hour];el.title=hours[hour]+" • Switch to "+hours[(hour+1)%hours.length]+" (T)"};dirty=true;};
  const clock=()=>setHour((hour+1)%hours.length);
  const lens=stargaze(()=>dirty=true,()=>hour,setHour);
  $("nightView").onclick=lens.enter;
  document.querySelectorAll(".clock").forEach(el=>el.onclick=clock);
  setHour(hour);
  function graphics(){high=!high;$("graphics").textContent=high?"Fine":"Fast";resize();}
  $("graphics").onclick=graphics;
  fleet.forEach((car,i)=>{
    const btn=document.createElement("button"),pic=new Image(),span=document.createElement("span");
    btn.className="card";pic.src=cards[i];pic.alt="";
    span.textContent=specs[i][0];btn.append(pic,span);btn.onclick=()=>select(i);$("cars").append(btn);
  });
  w.reset(L);
  fleet.forEach((v) => scene.add(v.root));
  const updateWorld=await courseTask;
  const cast=contact(scene);
  const shades=widerShadows(renderer,grounds,weather);
  const mirrors=reflectionsOnCircuit(renderer,scene,grounds);
  for(let car of fleet){shades.install(car.root);mirrors.install(car.root);}
  function resize() {
    renderer.shadowMap.enabled=high;
    dirty = true;
    renderer.setPixelRatio(Math.min(high?1.55:1.0, (high?2250:1340)/Math.max(innerHeight,innerWidth), devicePixelRatio));
    renderer.setSize(innerWidth, innerHeight, false);
    cam.aspect = innerWidth / innerHeight;
    cam.updateProjectionMatrix();
  }
  resize();
  addEventListener("resize", resize);
  const compact = fleet.slice(),
    imported = new Map();
  let current = -1,
    ticket = 0,
    wantHD = location.protocol.startsWith("http")&&!location.search.includes("lite");
  const status = $("quality");
  const masterNames = specs.map(
    ([n], i) => (i === 4 ? "Lightning McQueen" : n) + ".glb",
  );
  // Retire GPU objects only once all passes have completed with the new scene.
  // ImageBitmap sources may be shared with clones. Leave their lifetime to the
  // browser when the last loader, material and depth-pass reference is gone.
  const retired=[];
  function draw(){
    output(scene,cam,dark,high,mode==="race");
    while(retired.length)dispose(retired.pop());
  }
  const dispose = (vehicle) => {
    const seen = new Set();
    vehicle.root.traverse((obj) => {
      if (!obj.isMesh) return;
      obj.geometry.dispose();
      for (const texture of Object.values(obj.material)) {
        if (texture?.isTexture && !seen.has(texture)) {
          seen.add(texture);
          texture.dispose();
        }
      }
      obj.material.dispose();
    });
  };
  async function highResolution() {
    const id = chosen,
      serial = ++ticket;
    if (current === id && wantHD) return;
    if (current >= 0) {
      const old = fleet[current];
      scene.remove(old.root);
      fleet[current] = compact[current];
      scene.add(fleet[current].root);
      old.lod(0);
      retired.push(old);
      current = -1;
      dirty = true;
    }
    if (!wantHD) {
      status.textContent = "Load 4K";
      return;
    }
    const file = imported.get(masterNames[id]);
    if (!file && location.protocol === "file:") {
      status.textContent = "Load 4K";
      return;
    }
    status.textContent = "Loading…";
    try {
      const data = file
        ? await file.arrayBuffer()
        : await fetch("Masters/" + encodeURIComponent(masterNames[id])).then(
            (r) => {
              if (!r.ok) throw Error("4K model missing");
              return r.arrayBuffer();
            },
          );
      if (ticket !== serial) return;
      const model = await car(id, data);
      if (ticket !== serial) {
        dispose(model);
        return;
      }
      scene.remove(fleet[id].root);
      fleet[id] = model;
      scene.add(model.root);
      shades.install(model.root);mirrors.install(model.root);
      current = id;
      dirty = true;
      status.textContent = "4K on";
    } catch (error) {
      if (serial === ticket) {
        status.textContent = "Load 4K";
        wantHD = false;
      }
      console.warn(error.message);
    }
  }
  status.onclick = () => {
    if (current === chosen) {
      wantHD = false;
      highResolution();
      return;
    }
    if (!imported.has(masterNames[chosen]) && location.protocol === "file:")
      $("masters").click();
    else {
      wantHD = true;
      highResolution();
    }
  };
  $("masters").onchange = async (e) => {
    for (const f of e.target.files)
      if (masterNames.includes(f.name)) imported.set(f.name, f);
    e.target.value = "";
    if (!imported.has(masterNames[chosen])) {
      status.textContent = "Choose " + masterNames[chosen];
      return;
    }
    wantHD = true;
    await highResolution();
  };
  function select(id) {
    dirty = true;
    chosen = (id + 8) % 8;
    highResolution();
    let [name, _, accent, kind, power, weight] = specs[chosen];
    $("name").textContent = name.toUpperCase();
    $("details").textContent = kind + "   ·   " + power + "   ·   " + weight;
    $("spec").style.borderColor = accent;
    Array.from($("cars").children).forEach((el, i) =>
      el.setAttribute("aria-pressed", i === chosen),
    );
    Array.from($("cars").children).forEach(
      (el, i) => (el.hidden = i >> 2 !== chosen >> 2),
    );
    $("switch").textContent = chosen < 4 ? "More cars  ›" : "‹  Tuners";
    w.reset(L);
    state[0][0] = -40;
    state[0][1] = -2.13;
    anim = 0;
    inspect.commit(chosen);
  }
  function position() {
    if(lens.open){
      let f=frame(3830),p=f.p;
      lens.pose(cam,f);
      for(const car of fleet)car.root.visible=false;
      dark=weather(hour,p,cam,false);
      shades.update(p,hour,high);
      emit([],p,anim,dark);cast([],dark);
      updateWorld(cam,p,high,dark,anim,"menu",0);
      return;
    }
    const visible=[];
    for (let i = 0; i < 8; i++) {
      const car=fleet[(i+chosen)%8],{root,body,wheels}=car,a=state[i],d=drives[i];
      root.visible=mode==="race" || i===0;
      if(!root.visible)continue;
      if(car.outfit)car.outfit(inspect.wardrobe);
      const f=frame(a[0],a[1]);
      root.position.copy(f.at(a[1],.003));
      root.quaternion.copy(f.quat);
      root.rotateY(-a[4]);
      body.position.y=-a[11];
      body.rotation.z=a[9];
      body.rotation.x=a[10];
      wheels.forEach(({wh,rotor,f,y},j)=>{
        const k=[0,2,1,3][j];
        wh.rotation.y=f<0?-a[6]:0;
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
      let target = frame(a[0] + Math.min(16, 7 + a[2] * 0.13)).at(
        a[1] * 0.85,
        1.12,
      );
      cam.fov = (cam.aspect <= 1 ? 78 : 59) + a[2] * 0.139;
      if (view === 0) {
        let back = frame(a[0] - 7.2);
        cam.position.copy(back.at(a[1] - 0.9 * a[4], 2.86));
        cam.lookAt(target);
      } else if (view === 1) {
        cam.position.copy(f.at(a[1], 1.22, 1.32));
        cam.lookAt(target);
      } else if (view === 2) {
        cam.position.copy(f.at(a[1] - 1, 1.18, 8));
        cam.lookAt(f.at(a[1], 0.82));
      } else {
        cam.position.copy(f.at(a[1] - 9, 16, -16));
        cam.lookAt(f.at(a[1], 0, 4));
      }
      cam.rotateZ(0.52 * Math.atan(f.bank));
    }
    cam.updateProjectionMatrix();
    dark=weather(hour,p,cam,mode==="menu");
    shades.update(p,hour,high);
    const t=mode==="menu"?anim:time;
    visible.forEach((car,i)=>{
       const distance=cam.position.distanceTo(car.root.position);
       car.root.visible=distance<350;
       let lod=mode==="menu"||(i===0&&high)?0:distance>(high?44:24)?2:distance>(high?11.5:6.5)?1:0;
       car.lod(lod);
       car.driver.update(cam,t,dark,state[i],drives[i],mode==="menu",inspect.demo,distance<90,inspect.lights,mode==='menu'?inspect.expression:0,mode==='menu'?inspect.travel**2*(3-2*inspect.travel):air[i][0],mode==="menu"?demoWear(inspect.wear):residue[i]);
    });
    updateWorld(cam,p,high,dark,t,mode,count);
    // Keep a stationary probe free of the player's own lighting and tyre shadow.
    if(high){emit([],p,t,dark);cast([],dark);}
    mirrors.update(f,p,a[1],high,hour,mode==='menu',fleet);
    emit(visible,p,t,dark);cast(visible,dark);
  }
  const fmt = (t) =>
    Math.floor(t / 60) + ":" + (t % 60).toFixed(3).padStart(6, "0");
  function place() {
    return w.rank();
  }
  function hud() {
    const a = state[0];
    $("pos").textContent = "P" + place() + " / 8";
    $("time").textContent = fmt(time);
    $("center").textContent =
      count > 0 ? Math.ceil(count) : time < 0.72 ? "GO" : "";
    $("speed").textContent = Math.round(a[2] * 3.6);
    $("nitrous").hidden=chosen>=4;
    $("tank").style.width=(100*drives[0][1])+"%";
    $("nitrous").classList.toggle("active",drives[0][2]>.05);
    $("gear").textContent = a[15];
    $("rpm").style.width = Math.min(a[17] * 100, 100) + "%";
    $("tyre").textContent =
      "Tyres " +
      Math.round(a[12]) +
      "°C   ·   " +
      Math.round(100 * a[13]) +
      "% load";
    let slow = !auto && a[2] > w.advisory() + 2;
    $("mode").style.color = slow ? "#ff9a61" : "white";
    $("mode").textContent = auto
      ? "Spectating"
      : slow
        ? "Brake · " + Math.round(w.advisory() * 3.6) + " km/h"
        : "Steering assist";
    $("drive").style.background = auto ? "#f4601d" : "#1b2636";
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
    soundIcon();
    if (sound && !audio) {
      const ctx = new AudioContext(),
        gain = ctx.createGain(),
        filter = ctx.createBiquadFilter();
      filter.type = "lowpass";
      gain.gain.value = 0;
      filter.connect(gain);
      gain.connect(ctx.destination);
      const osc = [1, 1.013, 2, 3].map((t) => {
        let o = ctx.createOscillator();
        o.type = "sawtooth";
        o.connect(filter);
        o.start();
        return o;
      });
      audio = { osc, gain, ctx, filter };
    }
    audio?.ctx.resume();
  }
  function updateAudio() {
    if (!audio) return;
    const { ctx, gain, filter, osc } = audio,
      t = ctx.currentTime,
      r = state[0][17];
    gain.gain.setTargetAtTime(
      sound && !paused && mode === "race" ? 0.026 : 0,
      t,
      0.05,
    );
    filter.frequency.setTargetAtTime(170 + 900 * r, t, 0.04);
    osc.forEach((o, i) =>
      o.frequency.setTargetAtTime(
        (26 + 123 * r) * [1, 1.013, 2, 3][i],
        t,
        0.02,
      ),
    );
  }
  function race(ai) {
    if(lens.open)lens.leave();
    if(inspect.open)inspect.leave();
    auto = ai;
    view = 0;
    mode = "race";
    document.activeElement.blur();
    count = 3;
    time = acc = 0;
    paused = false;
    w.reset(L);
    $("menu").hidden = $("overlay").hidden = true;
    $("hud").hidden = false;
    hud();
  }
  function home() {
    paused = false;
    mode = "menu";
    $("menu").hidden = false;
    $("overlay").hidden = $("hud").hidden = true;
    select(chosen);
  }
  function modal(end = false) {
    paused = true;
    $("overlay").hidden = false;
    $("heading").textContent = end
      ? "FINISH   /   P" + place()
      : mode === "menu"
        ? "CONTROLS"
        : "PAUSED";
    $("desc").innerHTML = end
      ? specs[chosen][0] + "   ·   " + fmt(time) + "   ·   One lap"
      : "W / ↑ Accelerate &nbsp; · &nbsp; S / ↓ Brake<br>A / D or ← / → Steer with assistance<br>Shift &nbsp; Tuner boost &nbsp; · &nbsp; Space &nbsp; Auto<br>T &nbsp; Time of day &nbsp; · &nbsp; L &nbsp; Lights<br>N &nbsp; Explore the night sky<br>I &nbsp; Inspect &nbsp; · &nbsp; G &nbsp; Graphics<br>C &nbsp; Change camera &nbsp; · &nbsp; M &nbsp; Sound<br>R &nbsp; Restart &nbsp; · &nbsp; Esc &nbsp; Pause";
    $("resume").textContent = end
      ? "RACE AGAIN"
      : mode === "menu"
        ? "CLOSE"
        : "RESUME";
    $("resume").onclick = () => {
      paused = false;
      $("overlay").hidden = true;
      if (end) race(auto);
    };
    $("return").hidden = mode === "menu";
  }
  $("help").onclick = () => modal();
  $("start").onclick = () => race(false);
  $("drive").onclick = () => (auto = !auto);
  $("pause").onclick = () => modal();
  $("camera").onclick = () => (view = (view + 1) % 4);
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
    keys[k] = 1;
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
      if (k === "Escape" || k === "Enter") $("resume").click();
      return;
    }
    if (lens.open){lens.key(k,e);return;}
    if(k==="KeyN"&&mode==="menu"&&!inspect.open){lens.enter();return;}
    if (k==="KeyT")clock();
    if (k==="KeyG")graphics();
    if (k==="KeyL")inspect.lamp();
    if (k === "KeyM") toggleSound();
    if (k === "Enter" && document.activeElement.tagName === "BUTTON") {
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
      if (k === "ArrowLeft" || k === "ArrowRight")
        select(chosen + (k === "ArrowLeft" ? -1 : 1));
      if (k === "Enter" || k === "Space") race(k === "Space");
    } else {
      if (k === "Escape" || k === "KeyP") modal();
      if (k === "KeyC") view = (view + 1) % 4;
      if (k === "Space") auto = !auto;
      if (k === "KeyR") race(auto);
    }
  });
  addEventListener("keyup", (e) => (keys[e.code] = 0));
  addEventListener("blur", () => {
    for (let k in keys) keys[k] = 0;
    if (mode === "race" && !paused) modal();
  });
  for (let btn of document.querySelectorAll("[data-k]")) {
    btn.onpointerdown = (e) => {
      btn.setPointerCapture(e.pointerId);
      keys[btn.dataset.k] = 1;
      if(btn.dataset.k!=="ShiftLeft")auto=false;
    };
    btn.onlostpointercapture = () => (keys[btn.dataset.k] = 0);
  }
  $("switch").onclick = () => select(chosen < 4 ? 4 : 0);
  select(0);
  function step(now) {
    if(globalThis.__apexWindow && !globalThis.__apexWindow()){
      if(audio?.ctx)audio.ctx.close().catch(()=>{});
      renderer.dispose();
      return;
    }
    const elapsed = Math.max(0, (now - last) / 1000),
      dt = Math.min(elapsed, 0.25);
    last = now;
    if (!paused) {
      anim += dt;
      if(mode==="menu"&&chosen===5&&inspect.slide(dt))dirty=true;
      if (mode === "race") {
        count -= elapsed;
        if (count <= 0) {
          acc += dt;
          while (acc >= 1 / 120) {
            time = w.tick(
              keys.KeyW || keys.ArrowUp || 0,
              keys.KeyS || keys.ArrowDown || 0,
              (keys.KeyD || keys.ArrowRight || 0) -
                (keys.KeyA || keys.ArrowLeft || 0),
              +auto,
              chosen,
              keys.ShiftLeft||keys.ShiftRight||0,
            );
            acc -= 1 / 120;
            if (state[0][16]) {
              modal(true);
              break;
            }
          }
        }
        hud();
      }
      if (dirty || mode !== "menu" || (inspect.open&&(chosen===1||chosen===3||inspect.demo))) {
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
      cam,scene,fleet,renderer,w,drives,air,state,residue,inspect,lens,select,position,render:draw,
      get hour(){return hour},set hour(i){setHour(i);},
      race,home,step,clock,get mode(){return mode},get chosen(){return chosen},
      set dt(v){anim=v;dirty=true;},set speed(v){time=v},set view(v){view=v},set high(v){high=v;resize()},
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

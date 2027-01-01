// Only audio I/O and parameter transport live in JavaScript. The gas,
// waveguides, tyre modes, traffic voices, panning, limiting and ramps
// belong to private Rust state inside a dedicated WebAssembly instance.
import acousticBinary from "./acoustics.wasm";
const moduleReady=WebAssembly.compile(acousticBinary);
const processorName='apex-cylinder-network-v1';
const FRAME=112;

// Self-contained for both a secure AudioWorklet and the compatibility
// route in browsers that do not expose AudioWorklet on local files.
function kernel(module,fs){
  const e=new WebAssembly.Instance(module).exports;
  const capacity=e.audio_init(fs,0);
  if(!capacity||e.audio_len()!==112)throw Error('Audio parameter layout');
  const u=new Float32Array(e.memory.buffer,e.audio_params(),112);
  const meters=new Float32Array(e.memory.buffer,e.audio_meters(),32);
  const stereo=new Float32Array(e.memory.buffer,e.audio_generate(1),capacity*2);
  let tail=0,rendered=0,blocks=0,paused=true;
  function receive(frame){
    if(!frame){
      if(!paused){paused=true;tail=Math.round(.157*fs);u[11]=0}
      return;
    }
    if(frame.length!==u.length)return;
    u.set(frame);paused=false;tail=0;
  }
  function write(l,r){
    if(paused&&tail<=0){l.fill(0);r.fill(0);return;}
    for(let pos=0;pos<l.length;pos+=capacity){
      const n=Math.min(l.length-pos,capacity);
      e.audio_generate(n);
      for(let j=0;j<n;j++){
        l[pos+j]=stereo[2*j];r[pos+j]=stereo[2*j+1];
      }
      rendered+=n;
      if(paused)tail-=n;
    }
    blocks++;
  }
  // Only called in development mode, never in a production render block.
  function status(){return {blocks,rendered,paused,meters:Array.from(meters),parameters:Array.from(u)}}
  return {receive,write,status};
}

function attach(kernel,name){
  class Motor extends AudioWorkletProcessor{
    constructor(options){
      super();
      const opts=options.processorOptions;
      const m=opts.module instanceof WebAssembly.Module?opts.module:new WebAssembly.Module(opts.module);
      this.core=kernel(m,sampleRate);
      this.port.onmessage=ev=>{
        if(ev.data==='status')this.port.postMessage(this.core.status());
        else this.core.receive(ev.data);
      };
      this.port.postMessage('ready');
    }
    process(inputs,outputs){
      this.core.write(outputs[0][0],outputs[0][1]);
      return true;
    }
  }
  registerProcessor(name,Motor);
}

let serial=0;
export function engineSound(ctx=new AudioContext({latencyHint:"interactive"}),game=null,onError=()=>{}){
  const name=processorName+'-'+(++serial);
  const provided=new Float32Array(FRAME);
  let node=null,path='loading',active=false,aborted=false,delivery=null,last=null,queued=[];
  function fail(e){
    aborted=true;active=false;
    if(node){node.disconnect();if(node.port)node.port.close()}
    onError(e);
  }
  function send(command){if(delivery)delivery(command)}
  function mute(){
    if(!active)return;
    active=false;send(null);
  }
  function control(frame){
    if(aborted)return;
    if(frame.length!==FRAME)throw Error('Expected 112 control values');
    if(frame!==provided)provided.set(frame);
    active=true;send(provided);
  }
  function status(){
    if(!delivery||aborted)return Promise.resolve(last);
    return new Promise(resolve=>{queued.push(resolve);send('status')});
  }
  function report(data){
    last=data;
    const next=queued.shift();if(next)next(data);
  }
  function update(enabled,prefs,chosen,view,lookBack=false){
    if(!enabled||aborted||!game){mute();return}
    // Rust groups the real per-wheel contact work, slip, loads, surface,
    // temperature, wear, throttle, shaft and opponent data into one frame.
    const ptr=game.sound_frame(chosen);
    if(!update.values||update.values.byteOffset!==ptr||update.values.buffer!==game.memory.buffer)
      update.values=new Float32Array(game.memory.buffer,ptr,FRAME);
    provided.set(update.values);
    provided[8]=prefs.motor*.01;provided[9]=prefs.tyres*.01;
    provided[10]=view===6&&!lookBack?1:0;
    provided[11]=prefs.volume*.0095;
    provided[44]=prefs.rivals*.01;
    provided[45]=lookBack||view===4?1:0;
    control(provided);
  }
  async function boot(){
    const compiled=await moduleReady;
    if(ctx.audioWorklet&&globalThis.AudioWorkletNode){
      // The module source is already in the initial JS bundle. This URL names
      // bytes in this document and requires no network or separate file.
      const src='('+attach.toString()+')('+kernel.toString()+','+JSON.stringify(name)+');';
      const url=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));
      try{
        await ctx.audioWorklet.addModule(url);
        const get=m=>new AudioWorkletNode(ctx,name,{numberOfInputs:0,numberOfOutputs:1,outputChannelCount:[2],processorOptions:{module:m}});
        try{node=get(compiled)}catch(e){node=get(acousticBinary)}
        await new Promise((resolve,reject)=>{
          node.onprocessorerror=()=>reject(Error('Worklet initialization failed'));
          node.port.onmessage=e=>{if(e.data==='ready')resolve();else report(e.data)};
          node.connect(ctx.destination);
        });
        node.onprocessorerror=()=>fail(Error('Worklet terminated'));
        path='worklet';delivery=m=>node.port.postMessage(m);
      }catch(e){
        if(node){node.disconnect();node.port.close();node=null}
        if(!ctx.createScriptProcessor)throw e;
      }finally{URL.revokeObjectURL(url)}
    }
    if(!node){
      const core=kernel(compiled,ctx.sampleRate);
      node=ctx.createScriptProcessor(1024,0,2);
      node.onaudioprocess=e=>core.write(e.outputBuffer.getChannelData(0),e.outputBuffer.getChannelData(1));
      path='compatibility';
      delivery=m=>m==='status'?report(core.status()):core.receive(m);
      node.connect(ctx.destination);
    }
    if(active)send(provided);
    return path;
  }
  const ready=boot().catch(e=>{fail(e);return 'failed'});
  return {ctx,ready,update,control,mute,status,get path(){return path},get active(){return active}};
}

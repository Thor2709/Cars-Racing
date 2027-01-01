// Regenerate transparent garage cards from the same GLBs used in the race.
const path=require("node:path"),fs=require("node:fs"),{chromium}=require("playwright"),sharp=require("sharp");
const root=path.resolve(__dirname,"../build");
const source=`
import * as T from "three";
import {GLTFLoader} from "three/examples/jsm/loaders/GLTFLoader.js";
const r=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});
r.setSize(840,480);r.setClearColor(0,0);
r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.08;
const scene=new T.Scene(),sky=new T.HemisphereLight(0xe4efff,0xa79180,1.41);
const key=new T.DirectionalLight(0xfff3db,3.4),rim=new T.DirectionalLight(0xc7e8ff,2.2);
key.position.set(4,9,-5);rim.position.set(-5,3,2);scene.add(key,rim,sky);
const c=document.createElement('canvas');c.width=512;c.height=256;
const ctx=c.getContext('2d');
for(const [x,y,w,h,colour] of [[0,0,512,256,'#8a9eb5'],[0,136,512,120,'#4c5156'],[0,0,512,72,'#a7bcd4'],[86,60,312,37,'#f7f9fe'],[0,121,512,13,'#fff'],[161,98,54,99,'#262733']]){
 ctx.fillStyle=colour;ctx.fillRect(x,y,w,h);
}
const texture=new T.CanvasTexture(c);texture.colorSpace=T.SRGBColorSpace;texture.mapping=T.EquirectangularReflectionMapping;
scene.environment=texture;scene.environmentIntensity=1.39;
window.snap=async id=>{
 const gltf=await new GLTFLoader().loadAsync('/model/'+id);
 const model=gltf.scene;scene.add(model);
 const cam=new T.PerspectiveCamera(22,840/480,.01,90);
 const box=new T.Box3().setFromObject(model,true),p=box.getCenter(new T.Vector3());
 const ext=box.getSize(new T.Vector3());
 const distance=Math.max(3.8,ext.z)*1.64;
 cam.position.copy(p).addScaledVector(new T.Vector3(.845,.221,-.647).normalize(),distance);
 cam.lookAt(p);cam.updateMatrixWorld();
 const screen=new T.Box3(),v=new T.Vector3();
 model.traverse(o=>{if(!o.isMesh)return;let a=o.geometry.attributes.position;
    for(let i=0;i<a.count;i+=2)screen.expandByPoint(v.fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld).project(cam));});
 let size=screen.getSize(v).clone(),center=screen.getCenter(v).clone();
 const factor=1.074*Math.max(size.x/2,size.y/2);
 cam.zoom=1/factor;cam.updateProjectionMatrix();
 cam.projectionMatrix.elements[8]=center.x/factor;
 cam.projectionMatrix.elements[9]=center.y/factor;
 r.render(scene,cam);scene.remove(model);
 return r.domElement.toDataURL('image/png').split(',')[1];
}
`;
(async()=>{
 const js=await require(path.join(root,'node_modules/esbuild')).build({stdin:{contents:source,resolveDir:root},write:false,bundle:true,format:'iife'});
 const server=require("node:http").createServer((req,res)=>{
  if(req.url==="/js"){res.setHeader("Content-Type","text/javascript");res.end(js.outputFiles[0].contents);return}
  if(/^\/model\/\d+$/.test(req.url)){res.setHeader("Content-Type","model/gltf-binary");fs.createReadStream(path.join(root,"models",req.url.slice(7)+'.glb')).pipe(res);return}
  res.setHeader('Content-Type','text/html');res.end('<!DOCTYPE html><body><script src="/js"></script></body>');
 });
 await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage']});
 try{
 const p=await b.newPage();
 p.setDefaultTimeout(240000);
 p.on('pageerror',err=>console.error(String(err)));
 await p.goto("http://127.0.0.1:"+server.address().port+"/");
 console.log("Ready");
 for(const q of process.argv.slice(2)){
  const id=Number(q);
  const image=Buffer.from(await p.evaluate(id=>snap(id),id),'base64');
  const web=await sharp(image).resize(504,288).webp({quality:92,alphaQuality:96}).toBuffer();
  const filename=path.join(root,'packed',id+'.webp');
  fs.writeFileSync(filename+'.tmp',web);fs.renameSync(filename+'.tmp',filename);console.log(id,web.length);
 }
 }finally{server.close();await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});

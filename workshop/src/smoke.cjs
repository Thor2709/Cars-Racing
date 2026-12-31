const fs=require('fs'),{chromium}=require('playwright')
const server=require('http').createServer((req,res)=>{
 let name=decodeURIComponent(req.url.slice(1))
 if(!/^Masters\/[\w ]+\.glb$|^play\.html$/.test(name)){res.writeHead(204);res.end();return}
 res.writeHead(200,{'Content-Type':name.endsWith('html')?'text/html':'model/gltf-binary'})
 fs.createReadStream('../revised/'+name).pipe(res)
}).listen(0,'127.0.0.1')
;(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']})
try{
const p=await b.newPage({viewport:{width:1280,height:770}})
p.setDefaultTimeout(360000)
p.on('pageerror',e=>console.log('error',e.message));p.on('console',c=>console.log(c.text().slice(0,160)))
await p.addInitScript(()=>{window.requestAnimationFrame=fn=>{window.doFrame=fn}})
await p.goto('http://127.0.0.1:'+server.address().port+'/play.html')
const hd=()=>p.waitForFunction(()=>document.querySelector('#quality').textContent==='4K on',null,{polling:300})
await hd()
console.log('4K Boost loaded')
async function snap(name){
 const jpg=await p.evaluate(()=>{window.doFrame(performance.now()+10);return document.querySelector('#scene').toDataURL('image/jpeg',.96).split(',')[1]})
 fs.writeFileSync('views/'+name+'.jpg',Buffer.from(jpg,'base64'))
 await p.screenshot({path:'views/'+name+'-ui.jpg',quality:94})
}
await snap('boost-track')
await p.evaluate(()=>document.querySelector('#switch').click())
await hd()
console.log('4K second grid',await p.locator('#name').textContent())
await snap('mcqueen-track')
await p.keyboard.press('Enter');await p.keyboard.down('w')
await p.evaluate(()=>{let r=WebGL2RenderingContext.prototype,d=r.drawElements,a=r.drawArrays,i=r.drawElementsInstanced
r.drawElements=r.drawArrays=r.drawElementsInstanced=()=>{}
let t=performance.now();for(let n=0;n<38;n++)window.doFrame(t+=150)
r.drawElements=d;r.drawArrays=a;r.drawElementsInstanced=i})
console.log('Manual speed',await p.locator('#speed').textContent())
await snap('race')
await p.keyboard.press('Escape');console.log(await p.locator('#heading').textContent())
}finally{await b.close();server.close()}
})()

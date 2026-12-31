const fs=require('fs'),{chromium}=require('playwright')
const js=require('esbuild').buildSync({entryPoints:['src/photo.js'],write:false,bundle:true,minify:true}).outputFiles[0].text
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King']
const server=require('http').createServer((req,res)=>{
 let m=req.url.match(/^\/([bga])([0-7]).glb$/)
 if(!m){res.writeHead(200,{'Content-Type':'text/html'});res.end('<body><script>'+js+'</script>');return}
 let p=m[1]==='a'?'models/'+names[m[2]]+'.glb':'../'+(m[1]==='b'?'grid8':'revised')+'/models/'+m[2]+'.glb'
 res.writeHead(200,{'Content-Type':'model/gltf-binary'});fs.createReadStream(p).pipe(res)
}).listen(0,'127.0.0.1')
;(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']})
try{
const p=await b.newPage()
p.on('pageerror',e=>console.log(e.message));p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,100))})
await p.goto('http://127.0.0.1:'+server.address().port+'/?w='+process.argv[2],{timeout:90000})
await p.waitForFunction(()=>!!window.draw,null,{timeout:90000})
for(const id of process.argv[4])for(const kind of process.argv[3]){
 let i=+id
 let r=await p.evaluate(([i,k])=>window.loadModel(i,k),[i,kind])
 console.log(i,kind,r.flat().map(v=>v.toFixed(2)).join(' '))
 for(const angle of process.argv.slice(5)){
 const jpg=await p.evaluate(([i,t])=>window.draw(i,t),[i,angle])
 fs.writeFileSync('views/'+kind+i+'-'+angle+'.jpg',Buffer.from(jpg,'base64'))
 }
}
}finally{await b.close();server.close()}
})()

const fs=require('node:fs'),path=require('node:path'),http=require('node:http')
const {chromium}=require('playwright')
const root=process.argv[2]
async function run(){
 const html=path.join(root,'photo-library.html')
 const server=http.createServer((req,res)=>{
  if(req.url!=='/'){res.writeHead(404).end();return}
  res.setHeader('Content-Type','text/html; charset=utf-8');fs.createReadStream(html).pipe(res)
 })
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium'})
 try{
  const p=await b.newPage({viewport:{width:1440,height:960}})
  const errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  await p.goto('http://127.0.0.1:'+server.address().port)
  await p.evaluate(()=>window.ready)
  await p.screenshot({path:path.join(root,'library.png')})
  for(const width of [1440,930,375]){
   await p.setViewportSize({width,height:870})
   if(await p.evaluate(()=>document.body.scrollWidth>innerWidth))throw Error('Overflow '+width)
  }
  if(await p.locator('#archive').isVisible()){
   if(!await p.locator('#read').textContent().then(s=>s.includes('boundary points')))throw Error('Missing high-density view')
   await p.check('#nodes')
   await p.click('#archive')
  }
  const result=await p.evaluate(async()=>{
   const photo=document.createElement('canvas')
   photo.width=500;photo.height=200
   const ctx=photo.getContext('2d')
   ctx.fillStyle='#272c33';ctx.fillRect(0,0,500,200)
   ctx.fillStyle='#edece5';ctx.fillRect(0,89,500,111)
   const line=Array.from({length:231},(_,i)=>[i*2+20,91])
   const grid=[500,200]
   const contours=traceLocal(nativeField(photo,grid),[['stripe',line,[0,230],false]])[0]
   if(contours.hit.filter(x=>x).length<225||contours.xy.some(p=>Math.abs(p[1]-89)>.4))throw Error('Missed straight edge')
   ctx.fillRect(0,0,500,200)
   if(traceLocal(nativeField(photo,grid),[['blank',line,[0,230],false]])[0].hit.some(x=>x))throw Error('Measured a blank image')
   if(!projected.views)return
   $('query').value='reviewVF-003.jpg';await refresh()
   if(current.photo!=='reviewVF-003.jpg'||$('projection').hidden||current.views[0].pose.cameraFrom!=='vf_camera.py · 3')throw Error('Missing same-photo archived camera')
   return [current.views[0].pose.paths.length,projected.views.length]
  })
  if(result){
    console.log('Archive projection and local edge tests passed',result)
    await p.setViewportSize({width:1520,height:1220})
    await p.locator('#nodes').uncheck()
    await p.locator('#detail').screenshot({path:path.join(root,'holden-archive.png')})
    await p.setViewportSize({width:375,height:870})
    if(await p.evaluate(()=>document.body.scrollWidth>innerWidth))throw Error('Archive too wide')
    await p.click('#clear')
  }
  await p.selectOption('#kind','study')
  await p.selectOption('#car','15')
  await p.fill('#query','p2vc-013')
  if(await p.locator('#name').textContent()!=='p2vc-013.jpg')throw Error('Failed to find reference')
  await p.click('#clear')
  const report=await p.evaluate(async()=>{
   let total=0
   const c=document.createElement('canvas')
   for(const r of data){
    for(const v of r.views){plot(c,v,null,true);total++}
   }
   // Synthetic byte-identical, renamed and same-length wrong files.
   const bytes=new Uint8Array([1,3,5,7]),hid=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))).map(v=>v.toString(16).padStart(2,'0')).join('')
   const good=new File([bytes],'renamed'),bad=new File([new Uint8Array([2,4,5,7])],'m30new-001.jpg')
   hashes.add(hid);sizes.add(bytes.length)
   await verify([bad])
   if(files.size)throw Error('False positive')
   await verify([good])
   if(files.get(hid)!==good)throw Error('No match')
   return {entries:data.length,grids:total}
  })
  if(errors.length)throw Error(errors.join('\n'))
  console.log('Filters, local SHA-256, all grids and 3 widths passed',report)
 }finally{server.close();await b.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})

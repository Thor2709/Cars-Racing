// Exercise the local ZIP reader, deduplication, EXIF extraction and JPEG export.
const path=require('node:path'), fs=require('node:fs'), http=require('node:http'), {chromium}=require('playwright')
async function main(root){
 const html=fs.readFileSync(path.join(__dirname,'preview-pack.html'))
 const s=http.createServer((r,w)=>{if(r.url!=='/')return w.writeHead(404).end();w.writeHead(200,{'Content-Type':'text/html'}).end(html)})
 await new Promise(resolve=>s.listen(0,'127.0.0.1',resolve))
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium'})
 try{
  const p=await b.newPage({viewport:{width:930,height:940}}),errors=[]
  p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(!/^(blob:|data:|http:\/\/127.0.0.1:)/.test(r.url()))errors.push(r.url())})
  await p.goto('http://127.0.0.1:'+s.address().port)
  for(const name of ['photos.zip','photos64.zip','folder']){
   await p.setInputFiles(name==='folder'?'#dir':'#zip',path.join(root,name))
   await p.waitForFunction(()=>!running)
   const status=await p.locator('#state').textContent()
   console.log(name,status,await p.locator('#stats').textContent())
   if(!status.startsWith('Finished.'))throw Error(status)
   const data=p.waitForEvent('download')
   await p.click('#files a')
   await (await data).saveAs(path.join(root,name+'-out.zip'))
   for(const width of [930,375]){
    await p.setViewportSize({width,height:930})
    if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Overflow '+width)
   }
  }
  if(errors.length)throw Error(errors.join(' '))
 }finally{await b.close();s.close()}
}
main(process.argv[2]).catch(e=>{console.error(e);process.exit(1)})

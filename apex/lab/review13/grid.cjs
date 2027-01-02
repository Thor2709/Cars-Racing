// Offline comparison. Keep photographs outside the race bundle.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http')
const sharp=require('sharp')
const {chromium}=require('playwright')
const [root,out,...requested]=process.argv.slice(2)
if(!out)throw Error('usage: node grid.cjs folder-with-study-results output [view14 ...]')
const names=['Porsche 944 Turbo S','Porsche 911 Turbo S','Aston Martin DB5','V8 Vantage · 1977','V8 Vantage · 2005','Vantage · 2026','BMW 730d xDrive','Volvo V70 R','Holden SS V Redline']
const notes=[
 'The project photograph shows raised lamps. The game pods are raised for this view.',
 'The project photograph shows the period 911 Turbo 3.3. Check the bumper equipment before changing the S body.',
 'The additional DB5 has different mirrors. Use the matched glass and headlight positions as cross-checks.',
 'Look for the reverse rake of the nose and the lower glass edge. The far mirror partly covers the door glass.',
 'The silver 4.3 provides a second oblique view. Avoid drawing conclusions where the wheel meets the shadow.',
 'The rear angle reveals the turn from the hatch into the boot and the rise over the rear axle.',
 'The reference is a 740d with M Sport trim. The grille and body style correspond to the G11.',
 'The earlier pillar chord had two marks. Compare 12 marks on the outside and 11 on the glass. No pixel file for this exact P2 front.',
 'The backlight and lamp stacks have independent loops. Exclude the aerial from the body outline.'
]
const views=requested.length?requested:fs.readdirSync(root).filter(k=>/^(view|car|guide)\d+[a-z0-9]*\.json$/.test(k)).map(k=>k.slice(0,-5))
const jpg=async(file,photo)=>'data:image/webp;base64,'+(await sharp(file).resize({width:photo?2650:2340,withoutEnlargement:true}).webp({quality:photo?97:95,effort:3}).toBuffer()).toString('base64')
const snap=n=>Math.round(n*100)/100
const brief=points=>points.map(row=>row.map(snap))
const registration=m=>JSON.stringify([m.car,m.size,m.cam,m.centre,m.crop,m.photoHash,m.supersample,
 m.parts.map(p=>[p.name,p.key,brief(p.source),p.measured])])
async function read(key,dir=root,prior=false){
 const d=JSON.parse(fs.readFileSync(path.join(dir,key+'.json')))
 const detailPath=path.join(dir,key+'-features.json')
 if(fs.existsSync(detailPath)){
   const more=JSON.parse(fs.readFileSync(detailPath))
   if(more.glbHash!==d.glbHash||more.photoHash!==d.photoHash||JSON.stringify(more.cam)!==JSON.stringify(d.cam))
      throw Error('Rebuild feature measurements for '+key)
   d.parts.push(...more.parts)
 }
 const registered=registration(d)
 const {car,size,credit,scale,manual,note,parts,old,view}=d
 const id=car-8
 const real=key.startsWith('view')
 let label=real?'Photo '+d.ref:(manual?'Hand trace '+d.ref:'Project photo '+car)
 let title=names[id]+(d.title?' · '+d.title:real?' · '+view.split('-').slice(1).join(' '):'')
 let url=''
 if(key.startsWith('car')&&!manual&&id<7)url=fs.readFileSync(path.resolve(__dirname,'../../show/real/'+car+'/Readme.txt'),'utf8').split('\n').find(v=>v.startsWith('https://'))
 const edges=new Set(),bad=[]
 let used=0
 for(let k=0;k<(d.faces||[]).length;k++){
   const tri=d.faces[k]
   if(!d.valid[k]){bad.push(tri);continue}
   used++
   for(let i=0;i<3;i++){
     const a=tri[i],b=tri[(i+1)%3]
     edges.add(Math.min(a,b)*100000+Math.max(a,b))
   }
 }
 // Preserve the actual marks before discarding the dense search seeds.
 // Edge fitting can move a landmark by several pixels.
 const earlier=old??parts.filter(p=>!p.detail).map(p=>brief(p.original.concat(p.closed?[0]:[]).map(i=>p.seed[i])))
 for(const p of parts){
   delete p.seed;delete p.station
   p.source=brief(p.source)
   if(p.game)p.game=brief(p.game)
   if(p.strokes)p.strokes=p.strokes.map(brief)
   if(p.repeat)p.repeat=p.repeat.map(snap)
   if(p.normal)p.normal=p.normal.map(snap)
 }
 const input=manual||prior?null:await jpg(path.join(dir,key+'-source.png'),true)
 const row={id:key,title,label,size,credit:credit+(key==='car14'?' · mesh overlay on a cropped image, CC BY-SA 4.0 · https://creativecommons.org/licenses/by-sa/4.0/':''),url,scale,manual,
   sourceFrame:d.sourceFrame,registration:d.registration,exclude:d.exclude,
   kind:real||d.sourceFrame?(d.kind||'Reference photograph'):'Project photograph',
   note:note||notes[id],parts,old:earlier,used,bad,edges:[...edges].map(k=>[Math.floor(k/100000),k%100000]),
   photo:d.photo&&brief(d.photo),game:d.game&&brief(d.game),input,shaded:await jpg(path.join(dir,key+'-model.png'),false)}
 // Pair only identical photo measurements and camera setups. Keep the
 // previous triangulation, excluded cells and part visibility independent.
 const file=process.env.BEFORE&&path.join(process.env.BEFORE,key+'.json')
 if(!prior&&file&&fs.existsSync(file)){
   const base=JSON.parse(fs.readFileSync(file))
   if(base.glbHash!==d.glbHash){
     const detailFile=path.join(process.env.BEFORE,key+'-features.json')
     if(fs.existsSync(detailFile))base.parts.push(...JSON.parse(fs.readFileSync(detailFile)).parts)
     if(registration(base)!==registered)throw Error('Inconsistent comparison '+key)
     row.before=await read(key,process.env.BEFORE,true)
   }
 }
 return row
}
async function run(){
 fs.mkdirSync(out,{recursive:true})
 const data=[]
 for(const key of views){data.push(await read(key));console.log(key,data.at(-1).used)}
 let html=fs.readFileSync(path.join(__dirname,'grid.html'),'utf8')
 const file=path.join(out,process.env.ATLAS?'feature-atlas.html':'mesh-review.html')
 fs.writeFileSync(file,html.replace('type="application/json">[]',()=> 'type="application/json">'+JSON.stringify(data).replaceAll('<','\\u003c')))
 const server=http.createServer((req,res)=>{
   if(req.url!=='/'){res.writeHead(404).end();return}
   res.setHeader('Content-Type','text/html; charset=utf-8');fs.createReadStream(file).pipe(res)
 })
 const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--disable-dev-shm-usage']})
 try{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
  const page=await browser.newPage({viewport:{width:2090,height:1420}})
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  await page.goto('http://127.0.0.1:'+server.address().port+'/')
  await page.evaluate(()=>window.ready)
  await page.evaluate(()=>document.body.classList.add('print'))
  const screenshot=async key=>page.locator('main').screenshot({path:path.join(out,key+'.png')})
  for(const [j,row] of data.entries()){
    await page.evaluate(async j=>{
      const features=all[j].parts.every(p=>p.detail)
      button('detail',features);button('wire',!features);button('nodes',!features)
      await view(j)
    },j)
    if(!row.parts.every(p=>p.detail))await screenshot(row.id)
    if(row.parts.some(p=>p.detail)){
      await page.evaluate(()=>{button('wire',false);button('nodes',false);button('detail',true);draw()})
      await screenshot(row.id+'-features')
      await page.evaluate(()=>{button('wire',true);button('nodes',true);button('detail',false);draw()})
    }
    if(row.before){
     const consistent=await page.evaluate(async()=>{
      focusOn(0)
      const coords=[z,cx,cy],active=d.id
      await swap()
      const compare=pressed('earlier')&&d===all[index].before&&active===d.id&&focus===0&&[z,cx,cy].every((n,i)=>n===coords[i])
      await swap()
      reset()
      return compare&&d===all[index]&&!pressed('earlier')
     })
     if(!consistent)throw Error('Before/after or zoom mismatch')
    }
    if(row.id==='car15'){
      await page.evaluate(()=>{z=3.1;cx=.219;cy=.219;button('old',true);draw()})
      await screenshot('volvo-pillar')
      await page.evaluate(()=>button('old',false))
    }
    if(row.id==='view14'){
      await page.evaluate(()=>focusOn(d.parts.findIndex(p=>p.name==='Vent')))
      await screenshot('holden-vent')
    }
  }
  await page.evaluate(()=>{document.body.classList.remove('print');reset()})
  for(const width of [1520,820,375]){
    await page.setViewportSize({width,height:860})
    if(await page.evaluate(()=>document.body.scrollWidth>innerWidth))throw Error('Grid too wide '+width)
  }
  await page.locator('#next').click()
  await page.locator('#plus').click()
  if(await page.locator('#old').isEnabled())await page.locator('#old').click()
  await page.locator('#clean').click()
  if(!await page.evaluate(()=>!pressed('bound')&&!pressed('wire')))throw Error('Clean toggle')
  if(errors.length)throw Error(errors.join('\n'))
  console.log('Verified',data.length,'pairs, 3 viewport widths, navigation, zoom and overlays')
 }finally{server.close();await browser.close()}
}
run().catch(err=>{console.error(err);process.exitCode=1})

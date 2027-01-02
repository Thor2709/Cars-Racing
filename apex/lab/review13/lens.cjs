const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const {chromium}=require('playwright')
const [root]=process.argv.slice(2)
async function run(){
 const data=JSON.parse(fs.readFileSync(path.join(root,'samples.json')))
 data.assets={}
 for(const image of new Set([data.photo,...[...data.trials,...data.fixed].map(v=>v.image)])){
  const file=path.join(root,image)
  data.assets[image]=image===data.photo?'data:image/png;base64,'+fs.readFileSync(file).toString('base64'):
   'data:image/webp;base64,'+(await sharp(file).webp({quality:94,effort:3}).toBuffer()).toString('base64')
 }
 const src=fs.readFileSync(path.join(__dirname,'lens.html'),'utf8')
 const html=src.replace('type="application/json">{}',()=> 'type="application/json">'+JSON.stringify(data).replaceAll('<','\\u003c'))
 fs.writeFileSync(path.join(root,'holden-camera.html'),html)
 const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--disable-dev-shm-usage']})
 try{
  const page=await browser.newPage({viewport:{width:2140,height:1220}})
  const errors=[]
  page.on('pageerror',error=>errors.push(String(error)))
  await page.setContent(html)
  await page.evaluate(()=>window.ready)
  await page.screenshot({path:path.join(root,'test.png')})
  for(const width of [1650,902,375]){
    await page.setViewportSize({width,height:940})
    if(await page.evaluate(()=>document.body.scrollWidth>innerWidth))throw Error('Overflow at '+width)
  }
  await page.evaluate(async()=>{
    for(const m of ['fixed','fit']){
      await choose(m)
      for(let j=0;j<rows().length;j++){
        $('slider').value=j
        await render()
        if(!Number.isSafeInteger(Math.round(rows()[j].focal))||$('focal').textContent!==num(rows()[j].focal)+' px')throw Error('Focal mismatch')
      }
    }
    await render(true)
    if($('first').getAttribute('aria-pressed')!=='true')throw Error('First camera')
  })
  await page.setViewportSize({width:2140,height:1220})
  await page.evaluate(()=>plates())
  await page.locator('main').screenshot({path:path.join(root,'holden-camera.png')})
  if(errors.length)throw Error(errors.join('\n'))
  console.log('Verified camera display with three widths and both lens modes')
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})

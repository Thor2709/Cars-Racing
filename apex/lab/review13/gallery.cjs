// Pack a local, lossless review from studio.cjs SET=review and inspect_car.py.
// The same file also prints a sheet per vehicle, including on an offline PC.
const fs=require('node:fs'), path=require('node:path');
const http=require('node:http');
const {chromium}=require('playwright');
const [renders,targets,folder]=process.argv.slice(2);
const photos=require('./panels.json');
const guides=require('./features/views.json');
if(!folder) throw Error('usage: node gallery.cjs STUDIO_DIR TRACE_DIR OUTPUT_DIR');
const cars=[
 [10,'Aston Martin','DB5','DB5','Check the curved boot below the glass, the painted light recesses and the oval headlamp rims.'],
 [11,'Aston Martin','V8 Vantage','1977','Check the reverse rake of the nose, the front valance and the lattice wheels.'],
 [12,'Aston Martin','V8 Vantage','2005','Follow the crease from the side vent into the door. Check the bonnet crown, grille and boot return.'],
 [13,'Aston Martin','Vantage','2026','Check the bonnet ridges, door reflections, trailing edge and the four outlets.'],
 [14,'BMW','730d xDrive M Sport','G11','Compare the two kidney surrounds and projector rings. Check the bright trim behind the front wheel.'],
 [15,'Volvo','V70 R AWD','P2','Check the load bay glass, vertical lamps, badge positions and twin exhaust. The side reference shows a later generation.'],
 [16,'Holden','Commodore SS V Redline','VF II','Check the side windows, grille surrounds and rear lamps. The earlier VF front is for comparison only.'],
 [8,'Porsche','944 Turbo S','944','Approved shape. Check the roof panel, wraparound glass, rear haunches and oval outlet.'],
 [9,'Porsche','911 Turbo S','930','Unchanged body for comparison. The project photo shows the Turbo 3.3, which has different bumper equipment.']
];
const views={approach:'Front three-quarter',depart:'Rear three-quarter',side:'Profile',above:'High angle',front:'Front',rear:'Rear'};
const serial=i=>String(i+1).padStart(2,'0');
const source=(dir,key)=>'data:image/png;base64,'+fs.readFileSync(path.join(dir,key+'.png')).toString('base64');
function traces(id){
 const slides=[];
 const add=(title,dir,key)=>slides.push({title,src:source(path.resolve(targets,'..',dir),key+'-features')});
 if(id<=14) add('Project photo · measured edges','griddoc','car'+id);
 if(id===13) add('Photo 05 · front','griddoc','view05');
 if(id===16){
  add('Photo 14 · front','griddoc','view14');
  add('Photo 16 · rear','griddoc','view16');
 }
 for(const [key,guide] of Object.entries(guides).sort(([a],[b])=>a.localeCompare(b))){
  if(photos[guide.pose].id===id)add('Hand trace · '+guide.title,'atlas','guide'+key);
 }
 return slides;
}
const data=cars.map(([id,make,name,tag,note],i)=>({
 id,make,name,tag,note,no:serial(i),
 studio:Object.entries(views).map(([key,title])=>({title,src:source(renders,id+'-'+key)})),
 traced:traces(id)
}));
fs.mkdirSync(folder,{recursive:true});
const file=path.resolve(folder,'road-cars.html');
fs.writeFileSync(file,fs.readFileSync(path.join(__dirname,'gallery.html'),'utf8').replace('/*CAR_DATA*/[]',()=>JSON.stringify(data)));
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--disable-dev-shm-usage']});
 const server=http.createServer((req,res)=>{
  if(req.url!=='/'){res.writeHead(404).end();return}
  res.setHeader('Content-Type','text/html; charset=utf-8');
  fs.createReadStream(file).pipe(res);
 });
 try{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const page=await browser.newPage({viewport:{width:1480,height:1000}});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  await page.evaluate(async()=>{await Promise.all(Array.from(document.querySelectorAll('main img'),i=>i.decode()))});
  await page.pdf({path:path.join(folder,'road-cars.pdf'),printBackground:true,preferCSSPageSize:true});
  for(let i=0;i<cars.length;i++){
   await page.locator('nav button').nth(i).click();
   const section=page.locator('main section:visible');
   if(await section.locator('img').count()!==6)throw Error('Missing studio views');
   await page.mouse.move(1,1);
   await section.screenshot({path:path.join(folder,'sheet-'+serial(i)+'.png')});
   if(data[i].traced.length){
    await page.locator('#traces').click();
    await page.evaluate(async()=>{await Promise.all(Array.from(document.querySelectorAll('main img'),i=>i.decode()))});
    if(await section.locator('img').count()!==data[i].traced.length)throw Error('Missing traces');
    await page.locator('#studio').click();
   }
  }
  await page.locator('main section:visible .tile').first().click();
  await page.keyboard.press('ArrowLeft');
  await page.keyboard.press('Escape');
  if(await page.locator('dialog').isVisible())throw Error('Lightbox stuck');
  for(const width of [1440,820,375]){
   await page.setViewportSize({width,height:810});
   if(await page.evaluate(()=>document.body.scrollWidth>innerWidth))throw Error('Page wider than screen');
  }
  if(errors.length) throw Error(errors.join('\n'));
  console.log(cars.length+' sheets, '+data.reduce((n,c)=>n+c.studio.length,0)+' studio images and '+data.reduce((n,c)=>n+c.traced.length,0)+' photo views.');
 }finally{server.close();await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});

// Manual editorial tool. No upload or scheduling. Usage from apex/
// node tools/interval.cjs dev/reports/2026-12-31-1146.json
const fs=require("node:fs"),path=require("node:path"),{chromium}=require("playwright");
const app=path.resolve(__dirname,'..');
process.chdir(app);
// Avoid embedding large repeated crops in the markup. Restrict image loads to
// the exact files resolved by layout, with no request sent to the network.
const galleryFiles=new Map();
function data(file,mime='image/jpeg'){
 const p=path.resolve(app,file);
 if(!p.startsWith(app+path.sep))throw Error(file);
 if(mime.startsWith('font/'))return 'data:'+mime+';base64,'+fs.readFileSync(p).toString('base64');
 const url='https://review.invalid/'+encodeURIComponent(file);
 galleryFiles.set(url,{path:p,contentType:mime});
 return url;
}
function layout(d){
const E=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
if(!/^[0-9-]+$/.test(d.id))throw Error(d.id);
// A compact comparison can show two independent details per side.
function side(file){
 if(file.camera){
   const [path,width,left,top]=file.camera;
   if(![width,left,top].every(Number.isFinite)||width<100||width>1400||left>0.01||top>0.01)
     throw Error("Invalid paired viewport");
   return '<div class="reference"><img src="'+data(path)+'" style="width:'+width+'%;left:'+left+'%;top:'+top+'%"></div>';
 }
 if(file.panel){
   return '<div class="settingView"><img src="'+data(file.panel)+'"></div>';
 }
 if(typeof file==='string')return '<img src="'+data(file,file.endsWith('.png')?'image/png':'image/jpeg')+'">';
 return '<div class="frames">'+file.map(([img,caption,zoom=1,y=0,x=50])=>{
   if(!(zoom>=1&&zoom<5&&Math.abs(x)<=100&&y>=0&&y<=300))throw Error("Bad inset placement");
   return '<figure><img src="'+data(img)+'" style="width:'+zoom*100+'%;left:'+(-x*(zoom-1))+'%;top:'+(-y)+'%"><legend>'+E(caption)+'</legend></figure>';
 }).join('')+'</div>';
}
function whole(rows){
 if(!rows?.length)return '';
 const both=rows.map(([name,a,b])=>{
  const views=v=>'<div class="cars">'+v.map(img=>'<img src="'+data(img)+'">').join('')+'</div>';
  if(a.length!==b.length || a.length<2 || a.length>4)throw Error('Full views need matching pairs');
  return '<div class="model">'+E(name)+'</div><article>'+views(a)+views(b)+'</article>';
 });
 return '<div class="full">'+both.join('')+'</div><div class="bar"><div>Before · Details</div><div>After · Details</div></div>';
}
// Comparison photographs are confined to the owner's review sheet.
// The public rendering uses mesh renders, measured traces and citation text.
function triple(item){
 const [a,b,ratio,left,top,source,label,sourceMime='image/jpeg',measure]=item;
 if(![ratio,left,top].every(Number.isFinite)||ratio<=0||ratio>1200)throw Error("Invalid reference crop");
 if(!['image/jpeg','image/png','image/webp'].includes(sourceMime))throw Error("Invalid image type");
 const privateFrame=process.env.OWNER_REVIEW==="1";
 const marks=reference=>{
  if(!measure)return '';
  const pts=[...measure.matched,...measure.landmarks.map(q=>q[reference?'target':'model'])];
  const p=pts.map(([x,y],i)=>{
   if(!Number.isFinite(x+y)||x<0||x>640||y<0||y>384)throw Error('Pick outside study frame');
   let colour=i<2?'#5bffe0':'#ffbf6b';
   const number=i<2?'':String(i-1);
   const dx=x>570?-22:22,dy=y<40?27:-12;
   return '<g transform="translate('+x+','+y+')"><circle r="10" fill="none" stroke="#080d17" stroke-width="5"/><circle r="10" fill="none" stroke="'+colour+'" stroke-width="2.5"/><text x="'+dx+'" y="'+dy+'" text-anchor="middle" stroke="#080d17" stroke-width="5" paint-order="stroke" fill="'+colour+'" style="font-size:22px;font-weight:700">'+number+'</text></g>';
  }).join('');
  return '<svg viewBox="0 0 640 384" class="dots">'+p+'</svg>';
 };
 const center=privateFrame?'<div><small>'+E(label)+'</small><div class="reference"><img src="'+data(source,sourceMime)+'" style="width:'+ratio+'%;left:'+left+'%;top:'+top+'%">'+marks(true)+'</div></div>':'';
 const [before,after]=d.pairLabels||['04  /  Before','05  /  After'];
 return '<section class="triple"><div><small>'+E(before)+'</small>'+side(a)+'</div>'+center+'<div><small>'+E(after)+'</small><div style="position:relative">'+side(b)+marks(false)+'</div></div></section>';
}
function gallery(section){
 const count=section.compact?2:1;
 if(!Array.isArray(section.items)||!section.items.length)return "";
 const title=section.heading?'<div class="figurehead">'+E(section.heading)+'</div>':"";
 const body=section.items.map(function(item){
  let html=triple(item);
  if(process.env.OWNER_REVIEW!=="1")html='<small class="shot">'+E(item[6])+'</small>'+html;
  return '<div class="slot">'+html+'</div>';
 }).join("");
 return title+'<div class="gallery g'+count+'">'+body+'</div>';
}
function table(c){
 if(!c)return '';
 const [top,...values]=c.rows;
 if(!values.every(r=>r.length===top.length))throw Error("Column count");
 const row=(v,element)=>'<tr>'+v.map(x=>'<'+element+'>'+E(x)+'</'+element+'>').join('')+'</tr>';
 return '<div class="figurehead">'+E(c.title)+'</div><table><thead>'+row(top,'th')+'</thead><tbody>'+values.map(r=>row(r,'td')).join('')+'</tbody></table><div class="legend">'+E(c.legend)+'</div>';
}
const body=`<!doctype html><meta charset="UTF-8"><style>
@font-face{font-family:Body;src:url(${data('build/body.woff2','font/woff2')})}
@font-face{font-family:Head;src:url(${data('build/title.woff2','font/woff2')})}
*{box-sizing:border-box}
body{margin:0;background:#0b121b;color:#f8fafc;font:500 30px/1.26 Body,Arial,sans-serif;padding:52px 62px 45px}
header,aside,.bar{display:flex;align-items:center;justify-content:space-between;gap:25px}
header{font-size:23px;letter-spacing:3.8px;color:#bcc8d6;border-bottom:2px solid #273746;padding-bottom:19px}
header span:first-child{display:flex;align-items:center}
header i{transform:skew(-27deg);display:block;background:#82eed7;width:13px;height:28px;margin-right:7px}header i:last-child{margin-right:23px;background:#38bab3}
h1{margin:19px 0 12px;font:normal 68px/1.05 Head;text-transform:uppercase}
.bar{font-size:24px;text-transform:uppercase;letter-spacing:3.8px;padding:0 0 13px;color:#afc1cf}
.bar>div{flex:1}
.bar>div+div,.accent{color:#82eed7}
article{display:grid;grid-template-columns:1fr 1fr;gap:20px}
img{display:block;width:100%;height:auto}
.row{padding:0 0 24px}
.caption{padding:14px 0 0;font-size:30px;color:#d8e2ed;line-height:1.17}
.caption span{color:#82eed7;margin-right:14px}
aside{border-top:2px solid #33434d;padding-top:21px;margin-top:8px;align-items:flex-start}
aside strong{font:normal 42px/1.05 Head;display:block;margin-right:20px}
aside>div{flex:1 1 0;color:#d3deea;font-size:26px;line-height:1.2}
aside>div+div{border-left:2px solid #304450;padding-left:24px}
.full{margin:5px 0 25px}
.model{font-size:23px;font-weight:650;letter-spacing:1px;color:#dbe2ee;margin:14px 0 7px}
.cars{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:5px;align-items:center}
.cars img{display:block;min-width:0}
.settingView{height:805px;display:flex;align-items:flex-start;justify-content:center;background:#080e17}
.settingView img{width:660px;max-height:805px;object-fit:contain;object-position:top}
.frames{display:grid;grid-template-columns:1fr 1fr;gap:10px}
figure{margin:0;width:100%;position:relative;overflow:hidden;aspect-ratio:1.625;background:#0f1726}
figure img{position:absolute;height:auto}
legend{position:absolute;top:0;left:0;font:600 21px/1.06 Body;background:rgba(7,17,29,.90);padding:9px 16px;color:#d4e6f2}
.gallery{display:grid;gap:11px 24px;margin:0 0 25px}
.gallery.g2{grid-template-columns:1fr 1fr}
.gallery.g2 .triple{gap:6px}
.gallery.g2 .triple small{font-size:18px}
.gallery .slot{min-width:0}
.gallery .triple small{white-space:nowrap;display:block;overflow:hidden;text-overflow:ellipsis}
.gallery .shot{font-size:22px;display:block;margin-bottom:5px;color:#f1c681}
.gallery .triple{margin:0}
.gallery+.figurehead{border-top:1px solid #38475c;padding-top:19px}
.triple{display:grid;grid-auto-columns:1fr;grid-auto-flow:column;gap:12px;margin:0 0 10px}
.triple>div{min-width:0}
.triple small{display:block;margin:0 0 6px;font-size:23px;color:#b3ced9}
.triple>div:last-child small{color:#81eddb}
.reference{background:#162330;aspect-ratio:5/3;position:relative;overflow:hidden}
.reference img{position:absolute}
.dots{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none}
.figurehead{margin:5px 0 11px;font-size:28px;letter-spacing:1px;color:#fff}
table{border-collapse:collapse;width:100%;text-align:left;font-variant-numeric:tabular-nums}
td,th{padding:9px 18px;border:1px solid #283c4e}
th{color:#c1d3e6;background:#182735;font-size:24px}
td{color:#ffd397;font-size:26px}
td:first-child{color:#e9f3fa}
tbody tr:last-child td:not(:first-child){color:#82eed7}
.legend{margin:12px 0 27px;color:#bcc8d6;font-size:23px}
footer{margin-top:29px;color:#9db2c4;font-size:24px}
</style>
<header><span><i></i><i></i>APEX RUN &nbsp; / &nbsp; ZANDVOORT</span><span>${E(d.date)} &nbsp; · &nbsp; ${E(d.range)} UTC</span></header>
<h1>${E(d.title)}</h1>
<div class=bar><div>${E(d.first||'Before')}</div><div>${E(d.last||'After')}</div></div>
${whole(d.whole)}
${d.galleries?d.galleries.map(gallery).join("")+'<div class="legend">'+E(d.credit)+'</div>':""}
${d.comparison?d.comparison.map(triple).join("")+'<div class="legend">'+E(d.credit)+'</div>':""}
${d.rows.map(([x,y,name,txt])=>'<section class="row"><article>'+[x,y].map(side).join('')+'</article><div class=caption><span>'+E(name)+'</span>'+E(txt)+'</div></section>').join('')}
${table(d.chart)}
<aside>${d.notes.map(([x,y])=>'<div><strong>'+E(x)+'</strong>'+E(y)+'</div>').join('')}</aside><footer>${E(d.footer)}</footer>`;
return body;
}
(async()=>{
 const dest=process.env.OWNER_REVIEW==="1"?"dev/reports/owner":"media/updates";
 fs.mkdirSync(dest,{recursive:true});
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage({viewport:{width:1960,height:700}});
  await p.route('**/*',route=>{
   const entry=galleryFiles.get(route.request().url());
   return entry?route.fulfill(entry):route.abort();
  });
  for(const file of process.argv.slice(2)){
  galleryFiles.clear();
  const d=JSON.parse(fs.readFileSync(file)),body=layout(d);
  await p.setContent(body,{timeout:120000});
  await p.evaluate(async()=>{
   await document.fonts.ready;
   if(Array.from(document.fonts).some(font=>font.status==='error'))throw Error('Font did not load');
   await Promise.all(Array.from(document.images,i=>i.decode()));
   for(const label of document.querySelectorAll(".gallery .triple small")){
     if(label.scrollWidth>label.clientWidth)throw Error("Long caption "+label.textContent);
   }
   if(document.documentElement.scrollWidth>1960)throw Error("Overflow");
   for(const a of document.querySelectorAll("article")){
    if(Math.abs(a.children[0].getBoundingClientRect().height-a.children[1].getBoundingClientRect().height)>5)throw Error("Use matched aspect ratios");
   }
  });
  await p.screenshot({path:dest+'/'+d.id+'.jpg',quality:93,fullPage:true,timeout:60000});
   console.log(d.id);
  }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});

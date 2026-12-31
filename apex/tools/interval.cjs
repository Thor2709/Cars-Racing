// Manual editorial tool. No upload or scheduling. Usage from apex/
// node tools/interval.cjs dev/reports/2026-12-31-1146.json
const fs=require("node:fs"),path=require("node:path"),{chromium}=require("playwright");
const app=path.resolve(__dirname,'..');
process.chdir(app);
function data(file,mime='image/jpeg'){
 const p=path.resolve(app,file);
 if(!p.startsWith(app+path.sep))throw Error(file);
 return 'data:'+mime+';base64,'+fs.readFileSync(p).toString('base64');
}
const d=JSON.parse(fs.readFileSync(process.argv[2]));
const E=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
if(!/^[0-9-]+$/.test(d.id))throw Error(d.id);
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
footer{margin-top:29px;color:#9db2c4;font-size:24px}
</style>
<header><span><i></i><i></i>APEX RUN &nbsp; / &nbsp; ZANDVOORT</span><span>${E(d.date)} &nbsp; · &nbsp; ${E(d.range)} UTC</span></header>
<h1>${E(d.title)}</h1>
<div class=bar><div>${E(d.first||'Before')}</div><div>${E(d.last||'After')}</div></div>
${d.rows.map(([x,y,name,txt])=>'<section class="row"><article>'+[x,y].map(q=>'<img src="'+data(q)+'">').join('')+'</article><div class=caption><span>'+E(name)+'</span>'+E(txt)+'</div></section>').join('')}
<aside>${d.notes.map(([x,y])=>'<div><strong>'+E(x)+'</strong>'+E(y)+'</div>').join('')}</aside><footer>${E(d.footer)}</footer>`;
(async()=>{
 fs.mkdirSync('media/updates',{recursive:true});
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage({viewport:{width:1960,height:700}});
  await p.setContent(body);
  await p.evaluate(async()=>{
   await document.fonts.ready;
   await Promise.all(Array.from(document.images,i=>i.decode()));
   if(document.documentElement.scrollWidth>1960)throw Error("Overflow");
   for(const a of document.querySelectorAll("article")){
    if(Math.abs(a.children[0].height-a.children[1].height)>5)throw Error("Use matched aspect ratios");
   }
  });
  await p.screenshot({path:'media/updates/'+d.id+'.jpg',quality:93,fullPage:true,timeout:60000});
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});

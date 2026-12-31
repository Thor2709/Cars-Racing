// Camera-locked comparisons for the road-car project.
const fs=require('node:fs'),sharp=require('sharp'),{registered,dim}=require('./pair.cjs');
const sub=process.argv[2]||'Study',prep=sub==='Study';
const dest='media/road/'+sub;
const ink='#101514',base='#191f1e',rule='#42504d',cream='#eef2ed',mute='#a9b6af',accent='#d4f669',cyan='#9ee3ff',red='#ffae85';
function text(x,y,word,size=29,col=cream,bold=400,end='start',ls=0){
 return '<text x="'+x+'" y="'+y+'" xml:space="preserve" font-family="DejaVu Sans" font-size="'+size+'" font-weight="'+bold+'" text-anchor="'+end+'" letter-spacing="'+ls+'" fill="'+col+'">'+word.replaceAll('&','&amp;').replaceAll('<','&lt;')+'</text>';
}
function rect(x,y,w,h,f=rule){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+f+'"/>'}
const line=(x1,y1,x2,y2,clr=rule)=>'<path d="M'+x1+' '+y1+' L '+x2+' '+y2+'" stroke="'+clr+'" stroke-width="2" />';
const sig=['Porsche-944-Turbo-S','Porsche-930-Turbo-S','Aston-Martin-DB5','Aston-Martin-V8-1977','Aston-Martin-V8-2005','Aston-Martin-Vantage','BMW-730d-xDrive'];
const notes=[
 ['Check the raised lamps and the lower intake.','The silver press car shows the 944 Turbo body.'],
 ['Check the wing, front bumper and wide arches.','The press image shows the period 3.3 Turbo.'],
 ['Check the bonnet scoop and glass covers.','Compare the grille and chrome bumper returns.'],
 ['Check the four round lamps and the valance.','The reference shows the early V540 body.'],
 ['Check the wing line, roof arc and front wheels.','The silver car is the early 4.3-litre coupe.'],
 ['Check the light bar and the four exhausts.','The reference shows the current standard coupe.'],
 ['Check the side glass, sill and M Sport bumper.','The reference is a 740d with the same G11 shell.']
];
async function page(car){
 const i=car.id,k=i-8,p=String(i).padStart(2,'0');
 const {alignment:m,contours:g,dimensions:d}=JSON.parse(fs.readFileSync(dest+'/'+p+'.json'));
 const [L,wide,height,wb]=d.spec_mm;
 const w=1050,h=630,x0=80,G=18,W=w*3+2*G+2*x0,H=1730,boxY=302;
 const sz=prep?1:1.6;
 const X=j=>x0+(w+G)*j;
 const scale=t=>Math.round(t*sz);
 let layers=[];
 let a=rect(x0,59,62,8,accent)+text(x0+87,75,'APEX RUN     /     ZANDVOORT',27,accent,700,'start',4);
 a+=text(W-x0,75,'ROAD CARS      /      '+(prep?'FIRST REVIEW':'BODY REVIEW')+'      /      0'+(k+1)+' OF 07',27,cream,700,'end',3);
 a+=text(x0,184,car.title,80,cream,700);
 a+=rect(W-x0-642,131,76,48,'#'+car.colour)+text(W-x0,170,car.paint,36,cream,400,'end');
 a+=line(x0,218,W-x0,218);
 const dir=(prep?'dev/coach':'show/real')+'/'+i;
 const files=[await registered(m,scale(w)),dir+'/Original/Photo.jpg',dir+'/Current/Photo.jpg'];
 for(let j=0;j<3;j++){
  let z=X(j);
  a+=text(z,277,['REFERENCE','BEFORE','AFTER'][j],28,j===2?accent:cream,700,'start',3);
  a+=text(z+w,277,['Photograph','First body loft',prep?'Detailed prototype':'4K master'][j],29,mute,400,'end');
  layers.push({input:await sharp(files[j]).resize(scale(w),scale(h)).toBuffer(),left:scale(z),top:scale(boxY)});
 }
 a+=text(x0,984,m.credit,29,mute);
 a+=text(X(1),984,'First model built for this project',29,mute);
 a+=text(X(2),984,'Fixed camera across all three views',29,mute);
 a+=line(x0,1030,W-x0,1030);
 a+=text(X(0),1100,'Outline comparison',42,cream,700);
 a+=text(X(1),1100,'Body dimensions',42,cream,700);
 a+=text(X(2),1100,'Camera check',42,cream,700);
 const [f,dx,dy]=m.photo;
 for(const [which,color] of [['photo',cream],['Original',red],['Current',accent]]){
  const xy=g[which].map(([x,y])=>[X(0)+128+(x*f+dx)*1.54,1121+(y*f+dy)*1.54]);
  a+='<path d="M'+xy.map(q=>q.map(u=>u.toFixed(2)).join(',')).join(' L')+' Z" stroke="'+color+'" stroke-width="'+(which==='photo'?6:3.5)+'" fill="none" stroke-linecap="round" stroke-linejoin="round"/>';
 }
 for(let [j,txt,col] of [[0,'Photograph',cream],[1,'Before',red],[2,'After',accent]]){
   const x=x0+76+315*j;a+=rect(x,1618,49,6,col)+text(x+71,1631,txt,27,col);
 }
 const data=[['Length',L],['Width without mirrors',wide],['Height without aerial',height],['Wheelbase',wb]];
 for(let j=0;j<data.length;j++){
  let y=1180+72*j;
  a+=text(X(1),y,data[j][0],33,mute)+text(X(1)+w-94,y,data[j][1].toLocaleString('en-US')+' mm',36,cream,700,'end');
  a+=line(X(1),y+23,X(1)+w-94,y+23);
 }
 a+=text(X(1),1528,notes[k][0],34)+text(X(1),1588,notes[k][1],34);
 const pct=p=>(100*p).toFixed(1)+'%';
 a+=text(X(2),1180,'Silhouette overlap',33,mute);
 a+=text(X(2),1272,pct(m.original.overlap),66,red,700)+text(X(2)+268,1267,'→',69,cream)+text(X(2)+391,1272,pct(m.current.overlap),66,accent,700);
 a+=text(X(2),1354,'Mean edge gap on the 800 px study',31,mute)+text(W-x0,1354,m.current.meanPx.toFixed(1)+' px',34,cream,700,'end');
 a+=text(X(2),1417,'Yaw   '+m.camera[0].toFixed(1)+'°       Pitch   '+m.camera[1].toFixed(1)+'°       Roll   '+m.camera[2].toFixed(1)+'°',32,cream);
 a+=line(X(2),1452,W-x0,1452);
 a+=text(X(2),1528,'Overlap measures the traced outline in this view.',32,mute)+text(X(2),1588,'It does not measure finish or accuracy in 3D.',32,mute);
 a+=line(x0,1672,W-x0,1672);
 const out=dest+'/0'+(k+1)+'-'+sig[k]+'.jpg';
 layers.push({input:Buffer.from('<svg width="'+scale(W)+'" height="'+scale(H)+'" viewBox="0 0 '+W+' '+H+'">'+a+'</svg>')});
 await sharp({create:{width:scale(W),height:scale(H),channels:3,background:ink}}).composite(layers).jpeg({quality:96,chromaSubsampling:'4:4:4'}).toFile(out);
 console.log(out);
}
(async()=>{for(let car of dim)if(process.argv.length<4||process.argv.slice(3).includes(String(car.id)))await page(car)})().catch(e=>{console.error(e);process.exitCode=1});

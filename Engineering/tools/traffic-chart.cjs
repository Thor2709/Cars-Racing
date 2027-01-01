// Draw the films' original 8-car grid at exactly the same simulation tick.
// Position data come only from tests/traffic.py --record 10 and the fitted circuit.
const {road,L}=require('../build/circuit.json');
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
const models=Object.values(require('../docs/FilmLaps06.json').candidates).map(v=>v.after.slice(-2));
const {body,gap}=require('../tests/footprints.cjs')({L,road});
const colours=['#e4e0ed','#62ceff','#b997fa','#ffa155','#ff6860','#b3d7fc','#7b93e1','#48d4e3'];
const names=['Boost','DJ','Wingo','Snot Rod','McQueen','Sally','Doc','The King'];
const out=path.resolve(__dirname,'../dev/traffic/pictures');
fs.mkdirSync(out,{recursive:true});
const text=(x,y,t,size=26,fill='#cfdfed',weight=500,anchor='start')=>'<text x="'+x+'" y="'+y+'" font-size="'+size+'" font-weight="'+weight+'" text-anchor="'+anchor+'" fill="'+fill+'">'+t+'</text>';
const point=(s,l=0,h=0)=>body([s,l,0,0,h],[0,0]);
function map(race,time=1250,centre=251){
 const k=race.track.findIndex(row=>row[0]===time);
 const poses=race.track[k].slice(2);
 const frame=(row,i)=>body([row[0],row[1],row[2],0,row[3]],models[i]);
 const box=poses.map(frame);
 const start=point(centre);
 const scale=25.4;
 const xy=({x,z})=>[720+scale*((x-start.x)*start.x1+(z-start.z)*start.z1),335+scale*((z-start.z)*start.x1-(x-start.x)*start.z1)];
 const km=h=>Math.round(h*3.6);
 const metres=s=>road[Math.floor(s*4096/L)&4095][5];
 const line=(pts,fill,stroke,width,d='')=>'<path d="M'+pts.map(pt=>pt.map(v=>v.toFixed(2)).join(' ')).join('L')+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+width+'" '+d+'/>';
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="696" viewBox="0 0 1440 696" font-family="DejaVu Sans"><rect width="1440" height="696" fill="#101d26"/>';
 const enc=Array.from({length:181},(_,i)=>centre-45+i*.5);
 const edge=(factor,c=0)=>enc.map(s=>xy(point(s,factor*metres(s)+c)));
 const top=edge(-1),bottom=edge(1);
 svg+=line([...top,...bottom.slice().reverse()],'#233341','#5f7583',3);
 for(let side of [-1,1]){
  svg+=line(edge(side,-side*.16),'none','#a6b6c1',2.5);
  svg+=line(edge(side,side*.30),'none','#354957',1.5);
 }
 for(let s=225;s<=278;s+=5){
  const p=xy(point(s,0)),x=xy(point(s,-metres(s))),b=xy(point(s,metres(s)));
  svg+=line([x,b],'none','#344959',1.3);
  if(!(s%10))svg+=text(x[0],x[1]-18,s+' m',23,'#abc2d1',500,'middle');
 }
 const overlap=box.map((b,i)=>box.some((a,j)=>i!==j&&gap(a,b)<0));
 const minimum=Math.min(...box.flatMap((b,i)=>box.slice(i+1).map(a=>gap(a,b))));
 poses.forEach((a,i)=>{
  const trace=race.track.slice(k-16,k+1).map(v=>xy(frame(v[2+i],i)));
  svg+=line(trace,'none',colours[i],2.3,'opacity=".7" stroke-dasharray="7,5"');
 });
 box.forEach((b,i)=>{
   const [x,y]=xy(b);
   const w=b.l*scale*2,h=b.w*scale*2;
   const degree=180/Math.PI*(Math.atan2(b.z1,b.x1)-Math.atan2(start.z1,start.x1));
   const c=colours[i];
   svg+='<g transform="translate('+x+' '+y+') rotate('+degree+')"><rect x="'+(-w/2)+'" y="'+(-h/2)+'" width="'+w+'" height="'+h+'" fill="'+c+'" fill-opacity=".17" stroke="'+c+'" stroke-width="2.5"/>';
   svg+='<rect x="'+(-w/2+3)+'" y="'+(-h/2+3)+'" width="'+(w-6)+'" height="'+(h-6)+'" rx="12" fill="'+c+'"/>';
   svg+='<path d="M'+(w*.24)+' '+(-h*.30)+'l7 '+(h*.30)+'l-7 '+(h*.30)+'h-9l6 '+(-h*.30)+'l-6 '+(-h*.30)+'z" fill="#143040"/>';
   svg+=text(-7,10,i+1,29,'#0b1b27',750,'middle')+'</g>';
 });
 svg+='<rect x="0" width="1440" height="85" fill="#122330"/>';
 svg+=text(30,53,'TURN 1     /     '+((time+1)/120).toFixed(3)+' s',31,'#e5eff6',700);
 svg+=text(1404,53, (minimum<0?'Envelope overlap   ':'Minimum gap   ')+Math.round(100*Math.abs(minimum))+' cm',31,minimum<0?'#ffab90':'#86ead0',700,'end');
 svg+='<rect x="0" y="554" width="1440" height="142" fill="#142632"/>';
 for(let i=0;i<8;i++){
   const x=27+i*177;
   svg+=text(x,603,(i+1)+'   '+names[i],24,colours[i],700);
   svg+=text(x,654,km(poses[i][2])+' km/h',25,'#e2eafa');
 }
 return svg+'</svg>';
}
async function draw(tag,file){
 const data=JSON.parse(fs.readFileSync(file));
 const row=data.races.find(r=>r.id===0&&r.grid===0);
 if(!row||data.record!==10)throw Error('Use the class race with Boost at the back at 10-tick sampling');
 const svg=map(row);
 fs.writeFileSync(path.join(out,tag+'-bounds.svg'),svg);
 await sharp(Buffer.from(svg)).png().toFile(path.join(out,tag+'-bounds.png'));
}
(async()=>{await draw('before',process.argv[2]);await draw('after',process.argv[3])})().catch(e=>{console.error(e);process.exitCode=1});

// Reusable physical paint and enamel elements, drawn at their native resolution.
// This file contains the artwork, not external font or photographic assets.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
process.chdir(__dirname);
sharp.concurrency(1);sharp.cache(false);
const cars=require('./dimensions.json');
const slots={
 front:[20,22,2010,417],back:[2066,22,2010,417],script:[18,510,2400,412],
 hub:[3000,488,900,900],crest:[32,990,1600,1034],mark:[1700,1040,1200,340],
 lettering:[24,2072,4032,292],frontTyre:[30,2410,1996,306],rearTyre:[2062,2410,1996,306],dial:[32,2790,1180,1180],
 calliper:[1720,1430,1134,184],stamp:[2908,1430,1150,184],hand:[1720,1640,1512,392],mBadge:[3252,1650,801,350],
 rotor:[1290,2830,1180,1140],spec:[2510,2880,1510,442],paint:[2500,3500,1540,520]
};
const serif='DejaVu Serif',sans='DejaVu Sans',compact="Liberation Sans";
const circ=(x,y,r,c,z="",k=1)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'" '+(z?'stroke="'+z+'" stroke-width="'+k+'"':'')+'/>';
const rect=(x,y,w,h,c,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'" rx="'+r+'"/>';
const line=(p,c='#07090c',s=3,f='none')=>'<path d="'+p+'" fill="'+f+'" stroke="'+c+'" stroke-width="'+s+'" stroke-linejoin="round"/>';
const title=(x,y,str,size,fill,weight=700,f=sans,space=0,style="normal")=>'<text x="'+x+'" y="'+y+'" font-family="'+f+'" text-anchor="middle" font-size="'+size+'" font-style="'+style+'" letter-spacing="'+space+'" fill="'+fill+'" font-weight="'+weight+'">'+str+'</text>';
const K="#111215",W="#f4f4ee",S="#babfc4",G="#ccb073";
function patch(key,content,w,h){
 const [x,y,a,b]=slots[key];let sc=Math.min(a/w,b/h);
 return '<g transform="translate('+(x+(a-sc*w)/2)+' '+(y+(b-sc*h)/2)+') scale('+sc+')">'+content+'</g>';
}
function plate(key,name,x){
 const uk=x>=2&&x<=5,black=x===2||x===3&&process.env.APEX_COACHWORK==='6';
 const bg=black?K:(uk||x<2&&process.env.APEX_COACHWORK==='6')&&key==='back'?'#ffc428':W,fg=black?S:K;
 let s=rect(1,1,518,106,fg,9)+rect(3,3,514,102,bg,8);
 if(x===6){
   s+=rect(4,4,42,100,"#0b4491",5)+title(26,91,"D",28,W);
   for(let j=0;j<12;j++)s+=circ(25+13*Math.sin(j*Math.PI/6),30+13*Math.cos(j*Math.PI/6),1.9,"#ffd902");
 }
 s+=title(x===6?283:260,78,name,[60,67,68,64,65,64,68][x],fg,700,compact,4);
 return patch(key,s,520,108);
}
function shield(){
 let p='M50 41 Q300 -4 550 41 L550 346 Q546 646 300 734 Q53 646 50 346Z';
 let s=line(p,'#271f18',18,G)+line(p,'#f0cc73',8);
 for(let [x,y] of [[302,48],[62,356]]){
  for(let j=0;j<4;j++)s+=line('M'+(x+(y>300?Math.round(11.5*j*j):0))+' '+(y+j*72)+' H'+(x+235)+' v64 H'+(x+(y>300?Math.round(11.5*(j+1)*(j+1)):0))+'Z','#75542a',3,j%2?'#9c1a20':K);
 }
 for(let [x,y] of [[83,132],[327,370]]){
  for(let j=0;j<3;j++){
   let h=y+j*67;
   s+=line('M'+x+' '+h+' q85 -14 136 43 m-105 -46 l17 -27 m22 30 l19 -26 m10 40 l24 -22',K,12);
  }
 }
 s+=rect(73,45,454,64,G)+title(301,96,'PORSCHE',58,K,700,sans,8);
 s+=line('M182 234 H418 V363 Q417 477 300 536 Q182 477 182 363Z',K,9,G);
 s+=title(302,275,'STUTTGART',28,K,700,compact,1);
 s+=line('M255 455 L278 404 Q249 378 258 352 L239 327 L222 357 L236 316 L279 335 Q283 305 315 311 L345 291 L340 312 L372 339 L358 355 L329 338 Q342 389 303 404 L326 450 L309 459 L285 419 L265 463 Z M270 382 Q219 361 230 413 Q241 432 215 450',K,8,K);
 return s;
}
function wings(i){
 // The near-frontal VH photograph shows a shallow notch at both ends
 // of the centre line. Wing tips step in after every horizontal rib.
 const edge=i<4?'#8b6b3d':'#273130', modern=i===5;
 const shape=modern ?
  'M42 84 H551 Q592 86 600 117 Q608 86 649 84 H1158 C1150 230 932 319 773 344 L732 395 H468 L427 344 C268 319 50 230 42 84 Z':
  'M46 88H550 Q583 88 600 124 Q617 88 650 88H1154 L1133 139 H1114 L1091 190 H1072 L1042 240 H1026 L941 284 L907 289 L881 321 L663 401 L600 363 L537 401 L319 321 L293 289 L259 284 L174 240 H158 L128 190 H109 L86 139 H67 Z';
 let s=line(shape,edge,14,W);
 const rays=modern?[[1040,88],[935,88],[865,88],[813,88],[769,88],[740,88],[688,88]]:[[929,88],[858,88],[796,88],[741,88],[670,88]];
 for(let sign of [-1,1]){
  const high=modern?[[681,232,910,302],[756,209,998,260],[804,178,1071,213],[823,145,1126,160]]:
   [[678,229,863,327],[731,220,933,283],[791,207,1033,239],[831,181,1087,188],[840,142,1129,139]];
  let r=high.map(([x,y,a,b])=>line('M'+x+' '+y+' L'+a+' '+b,edge,5)).join('');
  for(let [x,y] of rays)if(x>851)r+=line('M'+x+' '+y+' L'+(x-51)+' 154',edge,4);
  r+=line('M603 219L663 398 M652 219L736 369 M710 219L803 346 M761 219L872 317',edge,5);
  if(!modern)r+=line('M941 89 Q882 298 600 319',edge,6);
  s+='<g transform="translate(600 0) scale('+sign+' 1) translate(-600 0)">'+r+'</g>';
 }
 s+=rect(354,127,492,106,edge,6)+rect(361,134,478,92,modern?(process.env.APEX_COACHWORK==='6'?'#174339':'#0e1111'):'#193f32',4);
 s+=title(602,200,'ASTON MARTIN',55,W,500,sans,1);
 return s+line(shape,edge,12);
}
function turbo(){
 // Joined, sloped strokes on the 944 and 930 lids.
 const p='M99 145H277M212 69L114 265Q100 302 155 302H194Q224 301 262 252L319 144L254 269Q244 300 281 302H330Q366 300 398 268L461 144L397 264Q376 307 443 301L494 299L574 145L543 209Q604 143 678 145H722 M854 53L742 262Q719 303 784 302H848C942 300 992 146 908 146H860Q834 147 797 176M1196 207Q1216 145 1149 145H1124C1036 144 965 302 1060 302H1096C1162 302 1193 236 1196 207ZM1610 88Q1560 56 1464 84C1367 112 1401 160 1468 183C1610 232 1483 343 1305 282';
 return '<g transform="translate(250 11) scale(1.18 1)"><path d="'+p+'" fill="none" stroke="#131516" stroke-width="43" stroke-linejoin="round" stroke-linecap="round"/></g>';
}
// Late impact bumper reflector. The seven characters share a wide
// rectangular construction and the end stroke is part of the small R.
// Coordinates follow the red-on-red panel visible in pr89r-028.
function reflectorLegend(outline=false){
 const g=[
  'M0 40V0H70Q79 0 79 9V18Q79 27 70 27H9V40ZM9 9V18H68Q70 18 70 16V11Q70 9 68 9Z',
  'M10 0H68Q78 0 78 10V30Q78 40 68 40H10Q0 40 0 30V10Q0 0 10 0ZM11 9Q9 9 9 11V29Q9 31 11 31H67Q69 31 69 29V11Q69 9 67 9Z',
  'M0 40V0H68Q78 0 78 10V17Q78 24 72 25Q78 29 78 40H69Q69 27 59 27H9V40ZM9 9V18H67Q69 18 69 16V11Q69 9 67 9Z',
  'M78 0V9H11Q9 9 9 11V14Q9 16 11 16H68Q78 16 78 26V30Q78 40 68 40H0V31H67Q69 31 69 29V26Q69 24 67 24H10Q0 24 0 14V10Q0 0 10 0Z',
  'M78 0V9H12Q9 9 9 12V28Q9 31 12 31H78V40H10Q0 40 0 30V10Q0 0 10 0Z',
  'M0 0H9V15.5H69V0H78V40H69V24.5H9V40H0Z',
  'M0 0H78V9H9V16H78V24H9V31H78V40H0Z'
 ];
 // A separate, much thinner outline for the transaxle car's foil strip.
 if(outline)return '<g transform="translate(33 19) scale(5.833 6.32)">'+g.map((p,i)=>'<path transform="translate('+(i*100.3)+' 0)" fill="none" stroke="#e4e5df" stroke-width="1.71" stroke-linejoin="round" d="'+p+'"/>').join('')+'</g>';
 return '<g transform="translate(36 16) scale(6.513 6.5)">'+g.map((p,i)=>'<path transform="translate('+(i*88.3)+' 0)" fill-rule="evenodd" fill="#dc1322" d="'+p+'"/>').join('')+'</g>';
}
function roundel(){
 let s=circ(256,256,239,K,W,11)+circ(256,256,147,W,W,4);
 for(let i of [0,180])s+='<g transform="rotate('+i+' 256 256)">'+line("M256 256 H109 A147 147 0 0 1 256 109Z","#3278b2",2,"#2079bf")+'</g>';
 for(let i=-1;i<=1;i++)s+='<g transform="rotate('+(i*43)+' 256 256)">'+title(256,90,"BMW"[i+1],72,W,700,sans)+'</g>';
 return s;
}
function stamp(key,i,circle=false){
 let s='';
 if(circle)s+=circ(600,600,562,K,S,13);
 if(circle&&i===4&&process.env.APEX_COACHWORK==='6'){
  s=circ(600,600,584,'#c0c1be','#474744',18)+circ(600,600,556,'#c4c6c3','#eeeeed',8)
 }
 if(circle && (i===2||i===3)){
  const face=i===2?'#a6abae':'#bdbfc1';
  s=circ(600,600,576,face,'#f5f1df',35)+circ(600,600,475,face,'#343435',15)+circ(600,600,383,face,'#3d3735',16);
  if(i===3&&process.env.APEX_COACHWORK==='6'){
   s=circ(600,600,570,'#c9c9c4','#ffffff',24)+circ(600,600,467,'#d3d4d1','#333638',31);
   for(const cx of [383,600,817])s+='<ellipse cx="'+cx+'" cy="600" rx="136" ry="302" fill="none" transform="rotate(5 '+cx+' 600)" stroke="#a51f21" stroke-width="54"/>';
  } else if(i===3)s+=line('M365 217 L752 219 926 545 720 904H399L230 553 346 327 725 326 787 428 412 429 328 553 445 793H670L784 552 724 495H365L414 614H637L609 682H521L472 629H358L461 759H658L729 586 643 491H414','#892515',13,'#a32525');
  else s=circ(600,600,546,'#95999c','#ced1d2',16)+circ(600,600,437,'#a5a9ad','#464a4d',24)+circ(600,600,379,'#86898b','#eeeded',19);
  return patch(key,s,1200,1200)
 }
 if(circle&&i===0) {
  let seal=shield().replaceAll(G,'#b4b5b6').replaceAll(K,'#696969').replaceAll('#9c1a20','#656565').replaceAll('#75542a','#58595b').replaceAll('#271f18','#555657');
  s=circ(600,600,590,'#bbbec1','#68686a',16)+'<g transform="translate(223 146) scale(1.23)">'+seal+'</g>'
 } else if(i<2)s+='<g transform="translate(201 98) scale(1.33)">'+shield()+'</g>';
 else if(i<6)s+='<g transform="translate(0 356)">'+(i===2&&process.env.APEX_COACHWORK==='6'?dbWings():wings(i))+'</g>';
 else s+='<g transform="scale(2.344)">'+roundel()+'</g>';
 return patch(key,s,1200,1200);
}
const cluster=require('./cluster.json');
function dial(i,r){
 // Angles increase clockwise from twelve. The simulation reads these
 // same endpoints from the cockpit manifest in the glTF file.
 const [last,step,units,first,end,red]=cluster[i][r?'tach':'speed'];
 const vintage=i===2||i===3,reverse=i===4&&r,digital=i>=5,cream=i===4;
 const major=last/step,n=major*(r?5:4);
 const ink=vintage?'#efeede':cream?'#ffffff':'#fafafa',rose=i<2?'#ff6d32':'#fb3822';
 const face=cream?'#424546':digital?'#101621':vintage?'#1a1a19':'#181818';
 let s=circ(500,500,490,face,vintage?'#aeaba6':K,6);
 if(vintage)s+=circ(500,500,441,face,ink,3);
 if(cream)s+=circ(500,500,474,face,'#acafa9',28)+circ(500,500,389,face,'#aeb1ae',12);
 if(digital){
   const accent=i===6?'#91b8de':'#b2d6af';
   s+=circ(500,500,464,face,accent,8)+circ(500,500,312,'#131820','#414950',10);
 }
 const at=(a,r)=>[500+r*Math.sin(a*Math.PI/180),500-r*Math.cos(a*Math.PI/180)];
 for(let j=0;j<=n;j++){
  const value=j*last/n,a=first+j/n*(end-first);
  const thick=j%(n/major)===0,c=value>=red?rose:ink;
  let bg=rect(thick?495:497,61,thick?10:6,thick?54:24,c);
  if(r&&value>=red)bg+=rect(491,16,18,36,rose);
  s+='<g transform="rotate('+a+' 500 500)">'+bg+'</g>';
  if(!thick)continue;
  const [x,y]=at(a,cream?345:320);
  s+=title(x,y+(r?27:20),''+(r?value/1000:value),r?78:56,c,vintage?500:600,compact);
 }
 if(cream){
  if(!r)for(let j=0;j<=16;j++){
    const a=first+20*j/(last*1.609344)*(end-first),[x,y]=at(a,248);
    s+=title(x,y+12,String(j*20),31,'#dfdfdb',400,compact);
  }
  const x=reverse?215:785;
  s+=rect(x-177,405,347,189,'#141611',26);
  s+=title(x,511,reverse?'V8':'VANTAGE',reverse?68:41,'#adc179',600,compact,3);
 }
 s+=title(500,cream?699:640,r?'RPM × 1000':units,cream?41:43,ink,500,compact,2);
 if(i<2)s+=title(500,338,r&&i===1?'turbo':'VDO',43,ink,500,compact,1,r?'italic':'normal');
 if(vintage)s+=title(500,341,'SMITHS',42,ink,500,compact,3);
 s+=circ(500,500,61,K,'#505251',6);
 return patch(r?'rotor':'dial',s,1000,1000);
}
function touring(){
 // Connected coachbuilder script, traced as strokes. The pair is
 // applied in local bonnet coordinates, with a cast edge.
 const path='M120 85 C107 32 32 74 61 116 C74 136 120 133 107 174 C87 217 23 185 38 154 M109 174 Q136 160 149 128 Q103 221 183 176 L208 121 Q164 225 235 160 L256 120 L198 251 M240 147 Q321 78 295 158 Q281 189 235 183 C282 209 348 157 355 140 Q356 118 335 130 C307 140 302 208 354 183 L402 137 L393 121 L427 122 Q370 208 433 182 C492 144 535 35 490 69 Q476 86 451 164 C438 201 481 201 527 148 Q553 111 519 130 C482 157 482 212 550 176 L616 127 C561 108 535 229 603 172 L636 122 C609 184 609 274 575 246 C563 224 632 190 670 157 L703 127 C661 100 599 217 679 176 L723 122 Q683 284 663 246 C645 221 710 197 764 156 C799 126 767 105 748 145 Q709 231 809 162 L839 135 L832 116 L875 123 Q832 196 878 177 C900 163 903 119 958 126 C893 116 851 231 944 169 L977 122 Q930 212 1008 165';
 return '<g transform="translate(55 8) scale(1.06 1.17)"><path d="'+path+'" fill="none" stroke="#f6f4ea" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/></g>';
}
// 4.3 rear script. Slanted outer strokes and the open extended g.
function vhLettering(){
 const path='M42 48L89 291 459 49 M550 131H380Q325 131 302 171L259 252Q246 281 277 281H438L518 133 445 281H537L615 132H790Q826 132 803 173L747 281H849L957 66M855 132H1056 M1288 132H1139Q1090 132 1061 177L1014 257Q1002 281 1035 281H1194L1279 132 1200 281H1291 M1578 132H1415Q1375 132 1351 172L1305 254Q1288 281 1328 281H1502L1577 132 1462 340Q1449 364 1419 364H1229 M1605 282H1802 M1640 217H1854L1885 162Q1905 132 1866 132H1725Q1684 132 1669 160L1606 275Q1602 282 1614 282';
 return '<g transform="translate(35 4) scale(1.225 .98)" fill="none" stroke="#fff" stroke-width="37" stroke-linejoin="round" stroke-linecap="square"><path d="'+path+'"/></g>'
}
function earlyVantage(){
 // Long right leg of the open V borders the other six characters.
 // Square lettering inside a narrow, raised silver enclosure.
 return '<g transform="translate(31 103) skewX(-8)"><path fill="#d3d5d2" fill-rule="evenodd" d="M21 12H188L327 79L454 12H1162V122H431L325 143ZM566 31L466 102H1138V31Z"/>'+
 title(822,92,'antage',93,'#d3d5d2',600,sans,15)+'</g>';
}
function dbWings(){
 const outline="M65 106 L1128 106 L1086 166 L1053 166 L1019 211 L945 220 L919 252 L675 324 L634 314 L596 346 L560 314 L522 324 L276 253 L250 220 L177 211 L143 166 L105 166 Z";
 let q=line(outline,"#aca49b",16,"#e6dfc4");
 for(const sign of [-1,1]){
  let h="";
  for(let j=0;j<6;j++)h+=line('M606 '+(149+j*25)+' L'+(1081-j*71)+' '+(121+j*31),'#ac894d',6);
  q+='<g transform="translate(596 0) scale('+sign+' 1) translate(-596 0)">'+h+'</g>';
 }
 q+=rect(461,107,270,52,'#252536',3)+title(596,145,'DAVID BROWN',31,W,600,sans,1);
 q+=rect(386,158,420,75,'#181c2a',4)+title(598,212,'ASTON MARTIN',48,W,600,sans,1);
 return q;
}
// Production tail lettering drawn from the Dubai rear detail.
function am6Tail(){
 const letters={
  A:'M6 94L47 6H58L96 94M29 58H76',
  S:'M81 17C65 1 25 0 15 19C1 50 84 42 83 72C81 98 31 102 8 82',
  T:'M5 8H94M49 9V94',
  O:'M49 6C109 6 109 95 49 95C-9 95 -9 6 49 6Z',
  N:'M10 94V7L89 94V7',
  M:'M8 94V7L53 62L94 7V94',
  R:'M12 94V8H54C98 8 96 51 55 51H12M53 51L93 94',
  I:'M19 7V94'
 };
 let out='',x=0;
 for(let c of 'ASTON MARTIN'){
  if(c===' '){x+=96;continue;}
  out+='<path transform="translate('+x+' 0)" d="'+letters[c]+'"/>';
  x+=c==='I'?83:147;
 }
 return '<g transform="translate(121 36) scale(2.4 2.24)" stroke="white" fill="none" stroke-linecap="square" stroke-width="11.7" stroke-linejoin="bevel">'+out+'</g>'
}
async function one(i){
 const db=i===2&&process.env.APEX_COACHWORK==='6';
 const series=i===0&&process.env.APEX_COACHWORK==='6';
 const late=i===1&&process.env.APEX_COACHWORK==='6';
 let car=cars[i],tyre=car.tyres,px=['944 TURBO S','930 TURBO S','DB 5','V8 1977','V8 2005','VANTAGE','M 730 D'][i],script=['turbo S','turbo S','DB5','V8 Vantage','V8 VANTAGE','V A N T A G E','730d'][i];
 let letters=['P O R S C H E','P O R S C H E','ASTON MARTIN','ASTON MARTIN','ASTON MARTIN','ASTON MARTIN','xDrive'][i];
 let a=plate('front',px,i)+plate('back',px,i)+stamp('hub',i,true)+stamp('crest',i)+dial(i,false)+dial(i,true);
 let font=i===2?serif:sans;
 let size=[227,227,253,202,183,185,246][i],ital=i<4;
 let o=i<2?turbo():title(1200,300,script,size,W,i===6?600:700,font,2,ital||i===6?'italic':'normal');
 if(i===4&&process.env.APEX_COACHWORK==='6')o=vhLettering();
 if(late||series){
   // The photographed rear lid carries the joined turbo script alone.
   o=o.replace(/M1610 88[^"]*/,'');
 }
 a+=patch('script',o,2400,412);
 a+=patch('mark',i===3&&process.env.APEX_COACHWORK==='6'?earlyVantage():db?touring():series?'<g transform="translate(12 50) scale(.292 0.81)">'+reflectorLegend()+'</g>':title(600,262,i===6?'M':i<2?'S':'V8',238,W,700,sans,4,'italic'),1200,340);
 let clr=i===1?K:W;
 a+=patch('lettering',i===5&&process.env.APEX_COACHWORK==='6'?am6Tail():series?reflectorLegend(true):late?reflectorLegend():title(2016,213,letters,220,clr,i===5?500:700,sans,i===6?5:58,i===6?'italic':'normal'),4032,292);
 for(const [k,key] of [[0,'frontTyre'],[3,'rearTyre']]){
   const rubber=tyre[k]+' / '+tyre[k+1]+' R '+tyre[k+2];
   a+=patch(key,title(998,228,rubber,196,'#4a4846',700,sans,19),1996,306);
 }
 a+=patch('spec',title(755,197,i===2?'RADIAL  •  TUBE TYPE':'RADIAL  •  TUBELESS',94,'#38393b',500,sans,14)+title(755,361,'RADIAL PLY',89,'#323438',500,sans,21),1510,442);
 // Lettering is a new drawing. Use dimensions from the same axle data
 // as the wheel model, including cars with different rear tyre widths.
 const mark=['P O R S C H E','P O R S C H E','','','ASTON MARTIN','ASTON MARTIN',''][i];
 if(mark)a+=patch('calliper',title(567,133,mark,112,'#f1f3f1',500,i===5?serif:compact,i===5?7:2),1134,184);
 a+=patch('stamp',title(575,130,i===3?'A V O N':i===2?'RADIAL':i>=4?'OUTSIDE':'RADIAL',119,'#494949',700,compact,11),1150,184);
 a+=patch('mBadge',line('M0 324L170 24H295L125 324Z','#4ca4ef',0,'#4ca4ef')+line('M128 324L298 24H416L246 324Z','#264584',0,'#264584')+line('M249 324L419 24H539L369 324Z','#d72d35',0,'#d72d35')+line('M372 324L542 24H639L639 206L721 24H796V324H721V214L676 324H578V197L504 324Z',W,0,W),801,350);
 let diagram='';
 const gears=[5,4,5,5,6,8,8][i];
 if(gears<7) {
   const column=gears===4?[['1','2'],['3','4'],['R','']]:gears===5&&(i===2||i===3)?[['R','1'],['2','3'],['4','5']]:[['1','2'],['3','4'],['5',gears===6?'6':'R']];
   for(let [a,[top,bottom]] of column.entries()){
    const x=506+246*a;
    diagram+=line('M'+x+' 117V'+(bottom?272:194),'#e0e3e6',14)+title(x,105,top,106,W,500,compact)+title(x,364,bottom,106,W,500,compact)
   }
   diagram+=line('M506 194H998',W,13);
 } else diagram=title(756,244,'P  R  N  D',163,W,500,sans,2);
 a+=patch('hand',diagram,1512,392);
 let buf=Buffer.from('<svg width="4096" height="4096" xmlns="http://www.w3.org/2000/svg">'+a+'</svg>');
 const file='textures/'+car.id+(late||series||db||(i===3||i===4||i===5)&&process.env.APEX_COACHWORK==='6'?'r6':'')+'.png';
 await sharp(buf).png().toFile(file+'.writing');
 fs.renameSync(file+'.writing',file);
}
(async()=>{fs.mkdirSync('textures',{recursive:true});fs.writeFileSync('uv.json.writing',JSON.stringify(slots,null,1)+'\n');fs.renameSync('uv.json.writing','uv.json');for(let i=0;i<7;i++)if(process.argv.length<3||process.argv.slice(2).includes(String(i+8)))await one(i)})().catch(e=>{console.error(e);process.exitCode=1})

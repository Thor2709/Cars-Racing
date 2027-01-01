// US EPA test car records with explicit provenance. SI around the WASM.
// Equivalent test mass is only applied to the rolling function. Do not
// replace the game mass with a dynamometer test class.
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const base=process.argv[3]||path.resolve(__dirname,'../build');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(base,'engine.wasm')))).exports;
const cars=JSON.parse(fs.readFileSync(path.join(base,'production.json'))),hz=120;
const rounded=(x,n=3)=>+(x).toFixed(n);
const records=[
 [12,'US early V8 Vantage manual, 4.3 L, MY06','early production proxy',3750,44.51,0.0008,0.021,'epa06'],
 [13,'Vantage automatic, 8 gears, MY25 and MY26','variant proxy',4250,52.07,0.2623,0.0224,'epa25'],
 [15,'V70 R AWD L5 MY04','variant proxy',4250,55.72,0.4095,0.01591,'epa04'],
 [14,'740i xDrive 8 speed MY17','G11 petrol, different powertrain',4750,56.2,-.245,.024,'epa17'],
 [16,'Chevrolet SS automatic 6 speed MY17','related sedan, different body',4250,48.52,.6406,.01499,'epa17']
];
const rho=98210/(287.05*293.15),lbf=4.4482216152605,mph=.44704;
const weights=[1260,1450,1210,1520,1480,1340,1650,1500,...cars.map(c=>c.weight)];
const sample=(kmh,row)=>{
 const [id,name,scope,lb,A,B,C]=row,v=kmh/3.6,m=v/mph;
 const mass=lb*.45359237,W=9.81*mass,h=9.81*weights[id],car=cars[id-8];
 const test=(A+B*m+C*m*m)*lbf;
 const aer=.5*rho*car.cdA*v*v;
 const old=aer+car.rolling*W;
 const p4=aer+car.rolling*W*(1+.000117*v*v);
 const model=aer+w.rolling_neutral(id,v,W);
 const game=aer+w.rolling_neutral(id,v,h);
 return {kmh,epa:rounded(test),aero:rounded(aer),fixed:rounded(old),speedOnly:rounded(p4),adjusted:rounded(model),nominalGame:rounded(game)};
};
const rms=(a,key,ref)=>Math.sqrt(a.reduce((s,q)=>s+(q[key]-q[ref])**2,0)/a.length);
const columns=['fixed','speedOnly','adjusted','nominalGame'];
const samples=records.map(row=>{
 const [id,us,scope,lb,A,B,C,source]=row,fit=[12,13,15].includes(id);
 const series=Array.from({length:21},(_,i)=>sample(15+5*i,row));
 const rmseN=Object.fromEntries(columns.map(key=>[key,rounded(rms(series,key,'epa'),4)]));
 if(fit)assert(rmseN.adjusted<.01);
 const car=cars[id-8],top=car.topKmh;
 for(let step=0;step<=top*2;step++){
  const v=step/2/3.6;
  const force=w.rolling_neutral(id,v,9.81*car.weight);
  assert(force>=.006*9.81*car.weight&&force<.046*9.81*car.weight);
 }
 console.log(id,rmseN);
 return {id,us,scope,fit,source,lb,A,B,C,mass:weights[id],cdA:car.cdA,rolling:car.rolling,top,rmseN,series};
});
const result={units:'Force N, speed km/h, equivalent weight lb, EPA A B C are lbf, lbf/mph, lbf/mph².',method:'Reference air at 20 °C and 98.21 kPa. Neutral road load estimate, zero yaw and pitch. Fixed, speed-only and adjusted use the same EPA mass class and nominal inflation. The nominalGame column substitutes unladen game weight. Fit=true rows verify a fitted curve, with no claim of independent validation. Related references are contextual only.',rho,columns,samples};
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result,null,1)+'\n');

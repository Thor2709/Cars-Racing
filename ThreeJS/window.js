// Included only in the website launcher. The downloadable offline game has no expiry.
// 00:00 in Europe/Amsterdam on 31 January 2027 = 23:00 UTC on 30 January.
const webDeadline=Date.parse('2027-01-30T23:00:00.000Z');
const buildingTime=Date.now();
let serverBase=0,clockBase=0,expired=false;
function inWindow(){
 if(expired)return false;
 const now=serverBase?serverBase+Math.max(Date.now()-clockBase,0):Date.now();
 if(now<webDeadline)return true;
 expired=true;
 document.title="Apex Run • Preview closed";
 document.body.replaceChildren();
 const frame=document.createElement("main");
 frame.style.cssText="position:fixed;inset:0;padding:8vw;display:grid;align-content:center;background:#111924;color:#f2f3f4;line-height:1.4;font:normal 1.1rem/1.55 system-ui";
 const h=document.createElement("h1");h.textContent="Apex Run";
 h.style.cssText="font-size:clamp(2rem,7vw,5rem);margin:0;color:#ff6c29";
 const p=document.createElement("p");
 p.textContent="The Zandvoort preview closed on 30 January 2027.";
 frame.append(h,p);
 document.body.append(frame);
 return false;
}
async function siteClock(){
 try{
  const result=await fetch('./index.html?check='+buildingTime,{method:'HEAD',cache:'no-store',signal:AbortSignal.timeout(4000)});
  const date=Date.parse(result.headers.get('date'));
  if(result.ok&&Number.isFinite(date)){
    clockBase=Date.now();serverBase=date;
  }
 }catch{/* The cached copy can still use its system clock. */}
 return inWindow();
}

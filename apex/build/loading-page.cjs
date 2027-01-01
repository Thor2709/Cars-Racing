// The plan contains physical downloads only. A master split at the
// static host's file-size limit is still one car in the garage.
function loadingPage(code,boot,circuit,vehicles) {
 const road=circuit.road.filter((_,i)=>i%5===0);
 const points=road.map(([x,z])=>[x,z]);
 const extent=[0,1].map(i=>[Math.min(...points.map(p=>p[i])),Math.max(...points.map(p=>p[i]))]);
 const [a,b]=extent[0],[c,d]=extent[1];
 const rect=[a-50,c-50,b-a+100,d-c+100].join(' ');
 const lines='M'+points.map(p=>p.map(Math.round).join(' ')).join('L')+'Z';
 const screen=`<div id="launchcard">
    <div class="loadrow"><span class="loadtag"><i></i> APEX RUN · 06 G</span><span id="loadpercent">0%</span></div>
    <svg viewBox="${rect}" aria-hidden="true">
      <path d="${lines}" fill="none" stroke="#384455" stroke-width="14" stroke-linejoin="round"/>
      <path id="loadroute" d="${lines}" fill="none" stroke="#ff672a" stroke-width="14" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" stroke-linejoin="round" stroke-linecap="round"/>
    </svg>
    <h1>ZANDVOORT</h1>
    <div id="loadphase" aria-live="polite">Downloading the full game</div>
    <div class="rail"><div id="loadbar" role="progressbar" aria-label="Game files" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"></div></div>
    <div id="loadline">Connecting</div>
    <div class="loadnote">All ${vehicles} cars with 4K models, the circuit and every sky</div>
 </div>`;
 const css=`#load{background:radial-gradient(ellipse at 50% 32%,#1b2c41,#0c121d 85%);text-align:center}
 #launchcard{width:min(425px,84vw);font-family:B,system-ui,sans-serif;color:#fafbff}
 .loadrow{display:flex;align-items:center;justify-content:space-between;letter-spacing:1px;font:22px Race,sans-serif}
 .loadtag i{display:inline-block;background:#ff672a;width:17px;height:16px;transform:skew(-24deg);margin-right:6px}
 #launchcard svg{width:100%;height:clamp(66px,25vh,252px);margin:clamp(6px,3vh,28px) 0}
 #launchcard h1{font:clamp(2.25rem,8vh,4.25rem)/1 Race,sans-serif;letter-spacing:.014em;margin:0 0 9px}
 #loadphase{font-size:clamp(14px,2.3vh,18px);color:#d1dcea}
 .rail{height:5px;background:#344356;border-radius:6px;overflow:hidden;margin:clamp(12px,3vh,26px) 0 12px}
 #loadbar{height:100%;width:0;background:#ff672a;transition:width .12s linear}
 #loadroute{transition:stroke-dashoffset .12s linear}
 #loadline{font-size:15px;font-variant-numeric:tabular-nums;color:#fafbff}
 .loadnote{font:13px/1.35 B,sans-serif;color:#abbcd3;margin-top:10px}
 @media(max-height:360px){#launchcard svg{height:13vh}#launchcard h1{font-size:26px}.loadnote{display:none}}
 @media(prefers-reduced-motion:reduce){#loadroute,#loadbar{transition:none}}`;
 return code.replace('</style>',css+'</style>')
    .replace('Load the selected car’s 4K GLB">Load 4K','Use the downloaded 4K model">Use 4K')
    .replace('<div class="logo"><i></i> LOADING ZANDVOORT</div>',screen)
    .replace(/<script>\s*\/\*APP\*\/\s*<\/script>/,'<script type="module" src="'+boot+'"></script>');
}
module.exports=loadingPage;

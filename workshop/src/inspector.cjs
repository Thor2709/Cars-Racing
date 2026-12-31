const fs=require("fs")
const js=require('esbuild').buildSync({entryPoints:['src/inspect.js'],loader:{'.glb':'binary'},write:false,bundle:true,minify:true}).outputFiles[0].text
const src=`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Grid 08 | Inspect</title>
<style>
body{margin:0;color:#edf3f6;background:#11191f;font:15px system-ui,sans-serif;display:flex;flex-direction:column;height:100dvh}
header,footer,div{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
header,footer{justify-content:space-between;padding:14px 18px}
b{color:#8be3cb;letter-spacing:.08em}select,button{background:#233039;color:inherit;border:1px solid #45535e;font:inherit;padding:8px 12px;border-radius:6px;cursor:pointer}
button[aria-pressed=true],#open{background:#8ce4cc;color:#09261f;font-weight:600}button:disabled{opacity:.5}
#stage{width:100%;display:block;flex:1;min-height:0;touch-action:none}
footer{font-size:13px;color:#bdc9cf}
@media(max-width:700px){header,footer{padding:10px;font-size:12px}button,select{padding:6px}header b{display:none}}
</style>
<header><div><b>GRID 08</b><select id="car" aria-label="Car"></select><button id="old">Before</button><button id="new" disabled>After</button></div>
<div><select id="shader" aria-label="Surface"><option value="0">Materials</option><option value="1">Clay</option><option value="2">Wireframe</option></select><button id="open">Load 4K models</button><input id="files" type="file" accept=".glb" multiple hidden></div></header>
<canvas id="stage"></canvas>
<footer><div><button data-angle="35">Reset</button><button data-angle="0">Front</button><button data-angle="90">Side</button><button data-angle="180">Rear</button><button data-angle="360">Top</button></div>
<span id="tip"></span><span title="Estimated bounding dimensions">W × H × L &nbsp; <b id="dims"></b></span><span>Drag to orbit · Scroll to zoom</span></footer>`
fs.writeFileSync("Inspect.html",src+'<script>'+js.replaceAll('</script','<\\/script')+'</script><script type="text/plain">'+fs.readFileSync('../revised/Three-LICENSE','utf8')+'</script>')

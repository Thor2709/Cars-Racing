const fs = require("fs");
const gltf = require("gltf-validator");
(async () => {
  const paths = process.argv.slice(2);
  if(!paths.length) throw Error("Supply GLBs");
  for (const f of paths) {
    const r = await gltf.validateBytes(new Uint8Array(fs.readFileSync(f)), { uri:f, maxIssues:400 });
    const {numErrors, numWarnings, numInfos, messages} = r.issues;
    const codes = new Set();
    console.log(f, r.info.totalTriangleCount, "triangles", numErrors, "errors", numWarnings, "warnings", numInfos, "notes");
    for(const m of messages) if(m.severity<2 && !codes.has(m.code)){
      console.log(m.code, m.message,m.pointer);codes.add(m.code);
    }
    if (numErrors || numWarnings) process.exitCode = 1;
  }
})();

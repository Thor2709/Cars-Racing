const fs = require("fs");
const gltf = require("gltf-validator");
(async () => {
  const paths = process.argv.slice(2);
  if(!paths.length) throw Error("Supply GLBs");
  for (const f of paths) {
    const r = await gltf.validateBytes(new Uint8Array(fs.readFileSync(f)), { uri:f, maxIssues:10000 });
    const {numErrors, numWarnings, numInfos, messages} = r.issues;
    const codes = new Set();
    console.log(f, r.info?.totalTriangleCount??"unknown", "triangles", numErrors, "errors", numWarnings, "warnings", numInfos, "notes");
    for(const m of messages) if(m.severity<2 && !codes.has(m.code)){
      console.log(m.code, m.message,m.pointer);codes.add(m.code);
    }
    if (!r.info || r.issues.truncated)throw Error("Incomplete glTF validation for "+f);
    if (numErrors || numWarnings) process.exitCode = 1;
  }
})();

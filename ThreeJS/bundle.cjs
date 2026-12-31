const fs = require("fs");
let script = require("esbuild").buildSync({
  entryPoints: ["main.js"],
  write: false,
  bundle: true,
  minify: true,
  loader: {".webp":"dataurl", ".glb":"binary", ".wasm": "binary", ".bin": "binary", ".jpg": "dataurl" },
}).outputFiles[0].text;
const licenses = ["Three-LICENSE", "Barlow-LICENSE", "Meshopt-LICENSE","Sky-LICENSE"]
  .map((n) => fs.readFileSync(n, "utf8"))
  .join("\n");
fs.writeFileSync(
  "play.html",
  fs
    .readFileSync("index.html", "utf8")
    .replace(
      /(title|body)\.woff2/g,
      (n) => "data:font/woff2;base64," + fs.readFileSync(n).toString("base64"),
    )
    .replace(
      "</html>",
      () =>
        '<script type="text/plain" id="licences">' +
        licenses +
        "</script></html>",
    )
    .replace("/*APP*/", () => script.replaceAll("</script", "<\\/script")),
);

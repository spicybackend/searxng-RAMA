// Render the RAMA app icon to the PNGs browsers pick up: favicon.png (used by
// SearXNG for rel=icon, apple-touch-icon and the OpenSearch <Image>) and the
// web-manifest 192.png / 512.png. Uses the sharp that SearXNG's client build
// already installs, so run it with the cwd at <searxng>/client/simple.
// Usage: node render-icons.cjs <app-icon.svg> <out img dir>
const path = require("path");
const fs = require("fs");
const sharp = require(require.resolve("sharp", { paths: [process.cwd()] }));
const [src, outDir] = process.argv.slice(2);
const svg = fs.readFileSync(src);
const sizes = { "favicon.png": 256, "192.png": 192, "512.png": 512 };
Promise.all(Object.entries(sizes).map(([name, px]) =>
  sharp(svg, { density: 72 * px / 24 }).resize(px, px).png({ compressionLevel: 9 })
    .toFile(path.join(outDir, name)).then(() => console.log(`icon ${name} ${px}px`))
)).catch((e) => { console.error(e); process.exit(1); });

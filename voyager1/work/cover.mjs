import { createRequire } from "module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto("http://127.0.0.1:8765/film.html");
await p.evaluate(() => {
  window.NOMARK = true;
});
for (const t of process.argv.slice(3).map(Number)) {
  await p.evaluate(async (t) => window.renderFrame(t), t);
  const d = await p.evaluate(() => document.querySelector("canvas").toDataURL("image/png"));
  require("fs").writeFileSync(
    `${process.argv[2]}/c_${t}.png`,
    Buffer.from(d.split(",")[1], "base64"),
  );
}
await b.close();

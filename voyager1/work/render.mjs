// usage: node render.mjs <t0> <t1> <out.mp4> [scale] [step]
import { createRequire } from "module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
import { spawn } from "child_process";
const [t0, t1, out, scaleArg, stepArg] = process.argv.slice(2);
const FPS = 30,
  scale = Number(scaleArg || 1),
  step = Number(stepArg || 1);
const W = Math.round((1080 * scale) / 2) * 2,
  H = Math.round((1920 * scale) / 2) * 2;
const f0 = Math.round(Number(t0) * FPS),
  f1 = Math.round(Number(t1) * FPS);
const browser = await chromium.launch({
  args: ["--disable-web-security", "--allow-file-access-from-files"],
});
const page = await browser.newPage({
  viewport: { width: 1080, height: 1920 },
  deviceScaleFactor: 1,
});
page.on("console", (m) => {
  if (m.type() === "error") console.error("page:", m.text());
});
page.on("pageerror", (e) => console.error("pageerror:", e.message));
await page.goto(`http://127.0.0.1:${process.env.PORT || 8765}/film.html`);
await page.evaluate(() => window.ready);
const ff = spawn(
  "ffmpeg",
  [
    "-v",
    "error",
    "-y",
    "-f",
    "image2pipe",
    "-framerate",
    String(FPS / step),
    "-c:v",
    "mjpeg",
    "-i",
    "-",
    "-vf",
    `scale=${W}:${H}:flags=lanczos,format=yuv420p`,
    "-c:v",
    "libx264",
    "-preset",
    "medium",
    "-crf",
    scale < 1 ? "22" : "14",
    "-r",
    String(FPS / step),
    out,
  ],
  { stdio: ["pipe", "inherit", "inherit"] },
);
const t = Date.now();
for (let f = f0; f < f1; f += step) {
  const b64 = await page.evaluate(async (tt) => {
    await window.renderFrame(tt);
    return document.getElementById("c").toDataURL("image/jpeg", 0.97).slice(23);
  }, f / FPS);
  if (!ff.stdin.write(Buffer.from(b64, "base64")))
    await new Promise((r) => ff.stdin.once("drain", r));
  if ((f - f0) % 150 === 0)
    console.log(`${out}: frame ${f}/${f1} ${((Date.now() - t) / 1000).toFixed(0)}s`);
}
ff.stdin.end();
await new Promise((r) => ff.on("close", r));
await browser.close();
console.log("done", out, ((Date.now() - t) / 1000).toFixed(0) + "s");

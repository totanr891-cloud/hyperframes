import { createRequire } from "module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const b = await chromium.launch();
const p = await b.newPage();
await p.goto("http://127.0.0.1:8765/film.html");
const T = await p.evaluate(async () => {
  await window.ready;
  return window.T;
});
console.log(JSON.stringify(T));
await b.close();

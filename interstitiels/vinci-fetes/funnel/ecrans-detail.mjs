// Assemble ecrans-detail.html (CSS repris de funnel.html), puis capture chaque écran
// en 1170 × 2532 dans detail/, la planche, et un PDF (une page par écran).
// Usage : node interstitiels/vinci-fetes/funnel/ecrans-detail.mjs
import { createRequire } from "node:module";
import { readFileSync, writeFileSync, mkdirSync, rmSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT_MODULE || "playwright");

const ici = path.dirname(fileURLToPath(import.meta.url));
const funnel = readFileSync(path.join(ici, "funnel.html"), "utf8");
const css = funnel.slice(funnel.indexOf("<style>") + 7, funnel.indexOf("</style>"));
const tpl = readFileSync(path.join(ici, "ecrans-detail.tpl.html"), "utf8");
writeFileSync(path.join(ici, "ecrans-detail.html"), tpl.replace("__CSS__", css));
const sortie = path.join(ici, "detail");
mkdirSync(sortie, { recursive: true });

const nav = await chromium.launch();
const page = await nav.newPage({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: 3 });
await page.goto("file://" + path.join(ici, "ecrans-detail.html"));
await page.evaluate(() => document.fonts.ready);
await (await page.$(".grille")).screenshot({ path: path.join(sortie, "planche-parcours.png"), scale: "css" });
await page.evaluate(() => document.body.classList.add("capture"));
const fichiers = [];
for (const e of await page.$$("section.ecran")) {
  const f = path.join(sortie, `ecran-${await e.getAttribute("data-nom")}.png`);
  await e.screenshot({ path: f }); fichiers.push(f);
}
// PDF : une page par écran, légende en dessous
const legendes = await page.$$eval(".legende", (ls) => ls.map((l) => [l.childNodes[0].textContent.trim(), l.querySelector("span").textContent]));
const pdf = await nav.newPage();
const pages = fichiers.map((f, i) => `<section><img src="${path.basename(f)}" /><h2>${legendes[i][0]}</h2><p>${legendes[i][1]}</p></section>`).join("");
const tmpHtml = path.join(sortie, "_pdf.html");
writeFileSync(tmpHtml, `<html><head><style>@page { size: 210mm 297mm; margin: 0; } body { margin: 0; font-family: sans-serif; color: #061866; }
section { height: 297mm; display: flex; flex-direction: column; align-items: center; justify-content: center; break-after: page; }
img { height: 235mm; border-radius: 8mm; box-shadow: 0 2mm 8mm rgba(6,24,102,.25); } h2 { margin: 7mm 0 1mm; font-size: 18pt; } p { margin: 0; color: #5a6072; font-size: 12pt; }</style></head><body>${pages}</body></html>`);
await pdf.goto("file://" + tmpHtml, { waitUntil: "load" });
await pdf.evaluate(() => Promise.all([...document.images].map((i) => i.complete ? null : new Promise((r) => { i.onload = r; i.onerror = r; }))));
await pdf.pdf({ path: path.join(sortie, "Truckfly-VINCI-parcours-ecran-par-ecran.pdf"), format: "A4", printBackground: true });
rmSync(tmpHtml);
await nav.close();
console.log(fichiers.length + " écrans");

"""Maquettes des nouveautés de décembre (captures anglaises traduites), une par écran et par langue.

    python3 maj-decembre/maquettes/rendre.py

Réutilise les calques de maj-6-4/tutos/traduction_ecrans.py. Écrit <écran>-<langue>.png (PNG transparent, ×4)
et planche-<écran>.png. L'anglais est la capture d'origine.
"""
import os, subprocess, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
TUTOS = ICI.parent.parent / "maj-6-4" / "tutos"
sys.path.insert(0, str(TUTOS))
from traduction_ecrans import calques, CSS  # noqa: E402
from PIL import Image  # noqa: E402

ECRANS = {"profil-camion": "camion-profil-en.png", "camion-plein-ecran": "camion-plein-ecran-en.png",
          "alerte-avec-vote": "alerte-vote-en.png", "alerte-sans-vote": "alerte-sans-vote-en.png"}
LANGUES = ["en", "fr", "de", "nl", "pl", "it", "es"]
FONTES = TUTOS.parent.parent / "ma-video" / "assets" / "fonts"

pages = []
for nom, image in ECRANS.items():
    l, h = Image.open(TUTOS / "assets" / image).size
    for lang in LANGUES:
        html = f"""<!doctype html><html><head><meta charset="UTF-8"><style>
@font-face {{ font-family: "Inter"; src: url("{FONTES}/Inter-Regular.otf"); font-weight: 400; }}
@font-face {{ font-family: "Inter"; src: url("{FONTES}/Inter-SemiBold.otf"); font-weight: 600; }}
@font-face {{ font-family: "Inter"; src: url("{FONTES}/Inter-Bold.otf"); font-weight: 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ background: transparent; }}
.z {{ position: relative; width: {l}px; height: {h}px; container-type: size; }}
.z img {{ display: block; width: 100%; height: 100%; }}
{CSS}</style></head><body><div class="z"><img src="{TUTOS}/assets/{image}">{calques(image, lang)}</div></body></html>"""
        f = ICI / f".{nom}-{lang}.html"
        f.write_text(html)
        pages.append((str(f), str(ICI / f"{nom}-{lang}.png"), l, h))

script = """
const { chromium } = require(process.env.PLAYWRIGHT_MODULE);
(async () => {
  const b = await chromium.launch({ executablePath: "/opt/pw-browsers/chromium" });
  for (const [src, out, w, h] of JSON.parse(process.argv[1])) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 4 });
    await p.goto("file://" + src); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: out, omitBackground: true }); await p.close();
  }
  await b.close();
})();
"""
subprocess.run(["node", "-e", script, __import__("json").dumps(pages)], check=True)
for f, *_ in pages:
    os.remove(f)
for nom in ECRANS:
    imgs = [Image.open(ICI / f"{nom}-{lang}.png") for lang in LANGUES]
    w, h = imgs[0].size
    planche = Image.new("RGBA", (w * len(imgs), h), (255, 255, 255, 255))
    for i, im in enumerate(imgs):
        planche.alpha_composite(im, (i * w, 0))
    planche.convert("RGB").resize((w * len(imgs) // 2, h // 2), Image.LANCZOS).save(ICI / f"planche-{nom}.png")
print("ok")

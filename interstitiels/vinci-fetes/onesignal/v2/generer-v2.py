"""Versions 2 de l'interstitiel (relance du 15/12) : CTA remonté, fausse question retirée, visuel allégé.
Part du code allégé validé (../noel-finale-corridor-leger.html) et remplace la carte."""
import re, pathlib
ICI = pathlib.Path(__file__).parent
base = (ICI.parent / 'noel-finale-corridor-leger.html').read_text()
logos = re.search(r'<div class="duo[^>]*>.*?</div>', base, re.S).group(0).replace(' entre" style="--d:0s"', '"')

CSS = """
/* ---------- Version 2 : CTA en haut, sans fausse question ---------- */
.card.v2 { height: auto; max-height: calc(100dvh - 32px); padding: 54px 22px 16px; display: flex; flex-direction: column; }
.v2 .duo { justify-content: center; margin-bottom: 18px; }
.v2 .badge { margin-bottom: 8px; }
.v2 h1 { font-size: 28px; }
.v2 .texte { font-size: 15px; }
.v2 .cta { height: 56px; font-size: 18px; margin-top: 16px; box-shadow: 0 8px 22px rgba(255,255,26,.25); }
.v2 .cta span { margin-left: 8px; font-size: 20px; line-height: 1; }
.v2 .plus-tard { margin-top: 10px; }
.v2 .illus { flex: none; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; margin-top: 16px; cursor: pointer; }
.v2 .illus svg { height: 100%; height: 200px; width: auto; border-radius: 14px; box-shadow: 0 10px 30px rgba(0,0,0,.35); }
.v2 .legende { font-size: 12.5px; color: rgba(255,255,255,.65); text-align: center; }
/* B : carte compacte */
.v2.compacte { height: auto; max-height: calc(100dvh - 32px); padding-top: 48px; }
.ligne { display: flex; gap: 14px; align-items: center; }
.ligne svg { width: 92px; height: auto; flex: none; border-radius: 10px; box-shadow: 0 6px 18px rgba(0,0,0,.35); cursor: pointer; }
.ligne h1 { font-size: 25px; }
@media (max-height: 760px) { .v2 .illus svg { height: 150px; } .v2 { padding-top: 46px; } .v2 h1 { font-size: 24px; } .v2 .duo { margin-bottom: 12px; } .v2 .cta { height: 50px; } }
"""

PICTO = '<svg viewBox="0 0 245 290" aria-hidden="true"><use href="#picto-corridor-xl" /></svg>'
NEIGE = re.search(r'<div class="neige">.*?</div>', base, re.S).group(0)
TEXTE = "Réponds à 3 questions sur le corridor de sécurité. Ça prend 1&nbsp;minute."
CTA = '<button class="cta jaune" id="quiz" data-onesignal-unique-label="noel-quiz">Je participe<span>→</span></button>'
TARD = '<button class="plus-tard" id="later" data-onesignal-unique-label="noel-later">Plus tard</button>'
HAUT = f'''<div class="ruban"></div>
<button class="fermer" id="close-x" data-onesignal-unique-label="noel-close-x" aria-label="Fermer">×</button>
{logos}
<span class="badge">Réservé aux 1&nbsp;000 premiers</span>'''

CARTES = {
 'a': f'''<section class="ecran nuit card v2">
{HAUT}
<h1>Pour les fêtes, <span class="jaune-txt">2&nbsp;mois de GPS</span> offerts</h1>
<p class="texte">{TEXTE}</p>
{CTA}
<div class="illus" data-quiz>{PICTO}<p class="legende">Pour la sécurité des patrouilleurs, je ralentis et je change de voie.</p></div>
{TARD}
</section>''',
 'b': f'''<section class="ecran nuit card v2 compacte">
{HAUT}
<div class="ligne"><svg viewBox="0 0 245 290" aria-hidden="true" data-quiz><use href="#picto-corridor-xl" /></svg>
<h1>Pour les fêtes, <span class="jaune-txt">2&nbsp;mois de GPS</span> offerts</h1></div>
<p class="texte">{TEXTE}</p>
{CTA}
{TARD}
</section>''',
}

for v, carte in CARTES.items():
    s = re.sub(r'<section class="ecran nuit card">.*?</section>', lambda m: carte, base, flags=re.S)
    s = s.replace('/* ---------- Ajustements pour', CSS + '/* ---------- Ajustements pour')
    s = s.replace('"interstitiel-noel-finale"', f'"interstitiel-noel-v2{v}"')
    # Le visuel ouvre aussi le quiz
    s = s.replace('document.getElementById("later")',
      'document.querySelectorAll("[data-quiz]").forEach(function (el) { el.addEventListener("click", function (e) { OneSignalIamApi.openUrl(e, buildTallyUrl()); }); });\ndocument.getElementById("later")')
    s = re.sub(r'<svg class="guirlande[^>]*>.*?</svg>', '', s)
    (ICI / f'noel-v2{v}.html').write_text(s)
    print(v, len(s.encode()) // 1024, 'Ko')

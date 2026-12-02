"""Génère les messages in-app GPS (reconnexion après la coupure du 24/11) de Michelin Truckfly.

    python3 scripts/generer_gps.py

Écrit dans gps-reconnexion/ :
- un fichier HTML autonome par segment, prêt à charger dans l'outil d'in-app (plein écran) ;
- apercu.html, qui affiche les 9 messages côte à côte au format téléphone.

Charte reprise de generer.py : Michelin Blue pour le visuel, Bib pour les titres, Inter pour
l'interface. Le jaune n'apparaît que sur fond bleu ; sur la feuille blanche, le bouton est bleu.
La police Bib est embarquée dans chaque fichier (base64) pour qu'il fonctionne seul.
"""

import base64
import html
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "gps-reconnexion"
SORTIE.mkdir(exist_ok=True)

BIB = base64.b64encode((RACINE / "assets/fonts/BIB-Bold.woff2").read_bytes()).decode()

# Deep links : exemples à remplacer par ceux de l'app. "#close" = fermer le message.
LIENS = {
    "login": "truckfly://login",
    "restore": "truckfly://restore-purchases",
    "manage": "truckfly://manage-subscriptions",
    "subscribe": "truckfly://subscribe",
    "close": "#close",
}

# --- Briques visuelles (même trait que les interstitiels Profil Trucker) -------------------

ICONES = {
    "connexion": '<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><polyline points="10 17 15 12 10 7"/><line x1="15" y1="12" x2="3" y2="12"/>',
    "restaurer": '<path d="M3 12a9 9 0 1 0 3-6.7"/><polyline points="3 3 3 9 9 9"/>',
    "cle": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "lieu": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "boussole": '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>',
    "coeur": '<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78L12 21.23l8.84-8.84a5.5 5.5 0 0 0 0-7.78z"/>',
    "ok": '<polyline points="5 12.5 10 17.5 19 7.5"/>',
    "cartes": '<rect x="2" y="7" width="15" height="10" rx="2"/><path d="M7 4h13a2 2 0 0 1 2 2v8"/><line x1="2" y1="11" x2="17" y2="11"/>',
}

COCHE = '<svg class="coche" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#34C759"/><path d="M6.5 12.5 L10.5 16.5 L17.5 8.5" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HORLOGE = '<svg class="coche" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#FFFF1A"/><circle cx="12" cy="12" r="6.5" fill="none" stroke="#061866" stroke-width="2.4"/><path d="M12 12 V8.5 M12 12 L14.5 13.5" stroke="#061866" stroke-width="2.4" stroke-linecap="round"/></svg>'

CAMION = """<svg class="camion entre" viewBox="0 0 320 170" aria-hidden="true">
  <circle cx="276" cy="34" r="18" fill="#FFFF1A"/>
  <rect y="138" width="320" height="32" rx="4" fill="#53565A"/>
  <path d="M10 154 H50 M80 154 H120 M150 154 H190 M220 154 H260 M290 154 H320" stroke="#FFFFFF" stroke-width="4"/>
  <rect x="18" y="42" width="186" height="88" rx="6" fill="#FFFFFF" stroke="#000e38" stroke-width="5"/>
  <rect x="18" y="96" width="186" height="10" fill="#061866"/>
  <path d="M210 130 V72 Q210 60 222 60 H262 Q274 60 280 72 L296 98 V130 Z" fill="#FFFF1A" stroke="#000e38" stroke-width="5" stroke-linejoin="round"/>
  <rect x="244" y="70" width="30" height="24" rx="4" fill="#BFD3F2" stroke="#000e38" stroke-width="3"/>
  <circle cx="58" cy="134" r="15" fill="#111111"/><circle cx="96" cy="134" r="15" fill="#111111"/>
  <circle cx="180" cy="134" r="15" fill="#111111"/><circle cx="266" cy="134" r="15" fill="#111111"/>
</svg>"""


def rond(icone, d=0):
    return (f'<div class="rond entre" style="--d: {d}s"><svg viewBox="0 0 24 24" aria-hidden="true">'
            f'{ICONES[icone]}</svg></div>')


def carte(titre, sous, etat=COCHE, d=0.25, icone="cartes", classe=""):
    return f"""<div class="carte entre {classe}" style="--d: {d}s">
          <span class="c-ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONES[icone]}</svg></span>
          <span class="c-txt"><b>{titre}</b><span>{sous}</span></span>{etat}
        </div>"""


def puces(*mots, d=0.5, coches=False):
    pref = '<i class="mini-ok">✓</i>' if coches else ""
    return '<div class="puces">' + "".join(
        f'<span class="entre" style="--d: {d + i * 0.15:.2f}s">{pref}{m}</span>' for i, m in enumerate(mots)) + "</div>"


ABO_ACTIF = carte("Abonnement GPS", "Actif", COCHE, icone="boussole")

# --- Les 9 messages ------------------------------------------------------------------------
# (fichier, segment, visuel, badge, titre, texte, boutons [(libellé, lien, style)], plus_tard)

MESSAGES = [
    ("01-invites", "Invités · 260", rond("connexion") + ABO_ACTIF + puces("Favoris", "Avis", "GPS poids lourd"),
     "Rappel", "N'oublie pas de te reconnecter&nbsp;!",
     "Ton abonnement est toujours actif. Reconnecte-toi pour retrouver tes favoris, tes avis et ton GPS poids lourd.",
     [("Je me reconnecte", "login", "cta"), ("Restaurer mes achats", "restore", "cta creux")], True),

    ("02-pas-rouverts", "Pas rouverts · 341", CAMION + ABO_ACTIF,
     "Rappel", "Te revoilà&nbsp;! N'oublie pas de te reconnecter",
     "Ton abonnement t'attend : parkings, douches, restos et GPS poids lourd. Reconnecte-toi en 2 secondes&nbsp;!",
     [("Je me reconnecte", "login", "cta"), ("Restaurer mes achats", "restore", "cta creux")], True),

    ("03-bloques", "Bloqués · 24", rond("restaurer")
     + carte("Abonnement GPS", "Sur ton compte Apple ou Google Play", HORLOGE, icone="boussole")
     + '<span class="faux-btn entre" style="--d: 0.5s">Restaurer mes achats</span>',
     "Rappel", "N'oublie pas de récupérer ton abonnement&nbsp;!",
     "Il t'attend : appuie sur « Restaurer mes achats » pour retrouver ton GPS et tout Michelin Truckfly sur ce compte.",
     [("Restaurer mes achats", "restore", "cta"), ("Me connecter à mon ancien compte", "login", "cta creux")], True),

    ("04-achat-refuse", "Achat refusé · 28", rond("cle")
     + carte("Abonnement GPS", "Bien enregistré", COCHE, icone="boussole")
     + carte("Activation", "En cours, on s'en occupe", HORLOGE, d=0.45, icone="cle"),
     None, "On s'occupe de ton abonnement",
     "Ton abonnement est bien enregistré, on règle un petit souci pour l'activer ici. Surtout, ne le rachète pas : on revient vers toi très vite&nbsp;!",
     [("OK, merci", "close", "cta")], False),

    ("05-inactifs", "Inactifs · 366", rond("lieu") + ABO_ACTIF + puces("Nouveaux lieux", "Avis", "GPS poids lourd"),
     None, "Ça fait plaisir de te revoir&nbsp;!",
     "Ton abonnement est toujours actif. Reconnecte-toi et découvre tout ce qui t'attend : nouveaux lieux, avis et GPS poids lourd.",
     [("Je me reconnecte", "login", "cta"), ("Restaurer mes achats", "restore", "cta creux")], True),

    ("06-deux-abonnements", "Deux abonnements · 2", rond("cartes")
     + carte("Ancien compte", "Abonnement GPS", '<span class="compte">1</span>', icone="boussole")
     + carte("Ce compte", "Abonnement GPS", '<span class="compte">2</span>', d=0.45, icone="boussole"),
     "Important", "Tu as deux abonnements Michelin Truckfly",
     "Un sur ton ancien compte, un sur celui-ci. Pense à résilier celui que tu n'utilises pas, depuis ton compte Apple ou Google Play.",
     [("Gérer mes abonnements", "manage", "cta")], True),

    ("07-abonnement-termine", "Abonnement terminé · 70", CAMION
     + carte("GPS poids lourd", "Itinéraires adaptés à ton camion", "", icone="boussole"),
     None, "Ton GPS poids lourd te manque&nbsp;?",
     "Retrouve des itinéraires adaptés à ton camion, en plus de tout Michelin Truckfly.",
     [("Je me réabonne", "subscribe", "cta")], True),

    ("08-reconnectes", "Reconnectés · 952", rond("coeur") + puces("Favoris", "Avis", "GPS poids lourd", coches=True, d=0.3),
     None, "Content de te revoir&nbsp;!",
     "Tout est en ordre : tes favoris, tes avis et ton GPS poids lourd sont prêts. Bonne route&nbsp;!",
     [("C'est parti", "close", "cta")], False),

    ("09-abonnement-recupere", "Abonnement récupéré · 70", rond("ok") + ABO_ACTIF,
     None, "Ton abonnement est bien là&nbsp;!",
     "Parkings, douches, restos et GPS poids lourd : profite de tout Michelin Truckfly. Bonne route&nbsp;!",
     [("C'est parti", "close", "cta")], False),
]

CSS = """
@font-face { font-family: "Bib"; src: url(data:font/woff2;base64,__BIB__) format("woff2"); font-weight: 700; }
:root {
  --bleu: #061866;
  --bleu-nuit: #000e38;
  --jaune: #ffff1a;
  --bleu-clair: #dce6f7;
  --gris: #6e6e73;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { height: 100%; }
body {
  font-family: "Inter", -apple-system, BlinkMacSystemFont, "Roboto", "Segoe UI", sans-serif;
  color: #000; background: var(--bleu-nuit);
  -webkit-font-smoothing: antialiased; -webkit-tap-highlight-color: transparent;
}
.ecran {
  position: relative; width: 100%; height: 100vh; height: 100dvh; overflow: hidden;
  display: flex; flex-direction: column;
  background: var(--bleu);
}
.fermer {
  position: absolute; right: 18px; top: calc(20px + env(safe-area-inset-top)); z-index: 3;
  width: 44px; height: 44px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  background: rgba(255, 255, 255, 0.16); color: #fff; text-decoration: none;
}
.fermer svg { width: 20px; height: 20px; }
/* Visuel bleu : prend la place que la feuille blanche, ajustée au texte, laisse libre */
.visuel {
  position: relative; flex: 1; min-height: 0;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px;
  padding: calc(64px + env(safe-area-inset-top)) 24px 52px;
  background: radial-gradient(120% 70% at 50% 0%, #10287f 0%, var(--bleu) 55%, var(--bleu-nuit) 100%);
}
.feuille {
  position: relative; margin-top: -28px; flex: none;
  background: #fff; border-radius: 28px 28px 0 0;
  padding: 28px 26px calc(22px + env(safe-area-inset-bottom));
  display: flex; flex-direction: column;
}
.badge {
  align-self: flex-start; margin-bottom: 12px; padding: 5px 12px; border-radius: 999px;
  background: var(--bleu); color: #fff; font-weight: 700; font-size: 12.5px;
}
h1 { font-family: "Bib", sans-serif; font-weight: 700; font-size: 28px; line-height: 1.12; color: #000; }
.texte { font-size: 16.5px; line-height: 1.45; color: #3a3a3c; margin-top: 12px; }
.cta {
  margin-top: 22px; min-height: 56px; padding: 12px 16px; border-radius: 14px;
  background: var(--bleu); color: #fff;
  display: flex; align-items: center; justify-content: center; text-align: center;
  font-weight: 700; font-size: 17px; text-decoration: none;
}
.cta + .cta { margin-top: 10px; }
.cta.creux { background: #fff; color: var(--bleu); border: 2px solid var(--bleu); }
.plus-tard {
  margin-top: 6px; min-height: 44px; display: flex; align-items: center; justify-content: center;
  color: var(--gris); font-size: 15px; font-weight: 600; text-decoration: none;
}
/* Éléments du visuel */
.rond {
  width: 104px; height: 104px; border-radius: 50%; background: var(--jaune);
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 0 0 12px rgba(255, 255, 26, 0.14);
}
.rond svg { width: 50px; height: 50px; fill: none; stroke: var(--bleu-nuit); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.camion { width: 300px; max-width: 100%; height: auto; }
.carte {
  display: flex; align-items: center; gap: 12px; width: 100%; max-width: 320px;
  background: #fff; border-radius: 16px; padding: 12px 14px; box-shadow: 0 8px 22px rgba(0, 0, 0, 0.16);
}
.c-ico { width: 44px; height: 44px; border-radius: 12px; background: var(--bleu-clair); flex: none; display: flex; align-items: center; justify-content: center; }
.c-ico svg { width: 24px; height: 24px; fill: none; stroke: var(--bleu); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.c-txt { display: flex; flex-direction: column; gap: 2px; flex: 1; min-width: 0; }
.c-txt b { font-size: 15px; }
.c-txt span { font-size: 13px; color: var(--gris); }
.coche { width: 24px; height: 24px; flex: none; }
.compte { width: 26px; height: 26px; border-radius: 50%; background: var(--jaune); color: #000; font-weight: 700; font-size: 13px; display: flex; align-items: center; justify-content: center; flex: none; }
.puces { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
.puces span { display: flex; align-items: center; gap: 6px; padding: 7px 14px; border-radius: 999px; background: rgba(255, 255, 255, 0.12); color: #fff; font-weight: 600; font-size: 13.5px; }
.mini-ok { font-style: normal; color: var(--jaune); font-weight: 700; }
.faux-btn { padding: 12px 22px; border-radius: 14px; background: var(--jaune); color: #000; font-weight: 700; font-size: 15px; }
/* Petite taille d'écran : on réduit le visuel pour garder la feuille entière */
@media (max-height: 700px) {
  .rond { width: 80px; height: 80px; } .rond svg { width: 38px; height: 38px; }
  .camion { width: 220px; }
  .visuel { gap: 10px; padding-bottom: 44px; }
  h1 { font-size: 25px; }
}
/* Animations d'entrée */
.entre { animation: entre 0.55s cubic-bezier(0.2, 0.9, 0.3, 1.2) both; animation-delay: calc(var(--d, 0s) + 0.25s); }
.feuille { animation: monte 0.45s ease-out both; }
@keyframes entre { from { opacity: 0; transform: translateY(14px) scale(0.96); } }
@keyframes monte { from { transform: translateY(40px); } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
""".replace("__BIB__", BIB)

FERMER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><line x1="6" y1="6" x2="18" y2="18"/><line x1="18" y1="6" x2="6" y2="18"/></svg>'


def message(segment, visuel, badge, titre, texte, boutons, plus_tard):
    bad = f'<span class="badge">{badge}</span>' if badge else ""
    btns = "\n      ".join(f'<a class="{style}" href="{LIENS[lien]}">{html.escape(lib, quote=False)}</a>'
                           for lib, lien, style in boutons)
    tard = f'\n      <a class="plus-tard" href="{LIENS["close"]}">Plus tard</a>' if plus_tard else ""
    titre_txt = html.unescape(titre).replace("\xa0", " ")
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>{titre_txt}</title>
<!--
  Message in-app Michelin Truckfly · segment GPS : {segment}
  À adapter à l'outil d'in-app (Braze, Batch, Airship...) :
  - truckfly://... : deep links d'exemple, à remplacer par ceux de l'app ;
  - href="#close" : ferme le message, à remplacer par l'appel de fermeture du SDK.
-->
<style>{CSS}</style>
</head>
<body>
  <main class="ecran" role="dialog" aria-modal="true" aria-labelledby="titre">
    <a class="fermer" href="{LIENS["close"]}" aria-label="Fermer">{FERMER}</a>
    <div class="visuel">
      {visuel}
    </div>
    <div class="feuille">
      {bad}
      <h1 id="titre">{titre}</h1>
      <p class="texte">{texte}</p>
      {btns}{tard}
    </div>
  </main>
</body>
</html>
"""


for fichier, segment, visuel, badge, titre, texte, boutons, plus_tard in MESSAGES:
    (SORTIE / f"{fichier}.html").write_text(message(segment, visuel, badge, titre, texte, boutons, plus_tard))

vignettes = "\n".join(
    f'<figure><figcaption>{i + 1:02d} · {html.escape(seg)}</figcaption>'
    f'<iframe src="{f}.html" title="{html.escape(seg)}"></iframe></figure>'
    for i, (f, seg, *_) in enumerate(MESSAGES))
(SORTIE / "apercu.html").write_text(f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Messages in-app GPS</title>
<style>
@font-face {{ font-family: "Bib"; src: url("../assets/fonts/BIB-Bold.woff2") format("woff2"); font-weight: 700; }}
body {{ margin: 0; background: #e9e7e4; font-family: "Inter", -apple-system, "Roboto", sans-serif; padding: 40px 16px 80px; }}
header {{ max-width: 1320px; margin: 0 auto 28px; }}
h2 {{ font-family: "Bib", sans-serif; font-size: 32px; color: #061866; margin: 0; }}
header p {{ color: #3a3a3c; margin: 6px 0 0; }}
main {{ max-width: 1320px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fill, 390px); gap: 32px 24px; justify-content: center; }}
figure {{ margin: 0; }}
figcaption {{ font-size: 13px; color: #3a3a3c; margin-bottom: 8px; font-weight: 600; }}
iframe {{ width: 390px; height: 844px; border: 0; border-radius: 40px; display: block; box-shadow: 0 20px 50px rgba(6, 24, 102, 0.22); }}
</style>
</head>
<body>
  <header>
    <h2>Messages in-app GPS</h2>
    <p>Reconnexion après la coupure du 24/11 · un message par segment d'abonnés GPS.</p>
  </header>
  <main>
{vignettes}
  </main>
</body>
</html>
""")
print("gps-reconnexion/ :", len(MESSAGES), "messages + apercu.html")

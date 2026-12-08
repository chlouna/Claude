"""Tutoriels Instagram des nouveautés (likes, photo de profil, langue, alerte péage).

    python3 maj-6-4/tutos/generer.py

Même style que le guide « Crée ton Profil Trucker » (guide-profil/) : intro et fin sur fond
Michelin Blue, étapes sur fond Off White avec pastille numérotée et titre en Bib, taps et zooms
sur les captures de l'app. Écrit une page par vidéo et par format (9x16 : 540 × 960, 16x9 :
960 × 540, rendues ×2). Toutes les animations sont en CSS avec des délais absolus ; rendre.mjs
avance la page image par image et en tire un MP4.

Captures dans assets/ : détourées depuis les images fournies (fond blanc rendu transparent).
"""

from pathlib import Path

from PIL import Image

from traduction_ecrans import calques, CSS as CSS_TRAD

ICI = Path(__file__).resolve().parent

# Chaque vidéo : durée et scènes. Une scène : (début, fin, fond, numéro, titre, sous-titre, image, actions).
# Actions (positions en % de la capture) : ("tap", x, y, t) · ("zoom", x, y, échelle, t_debut, t_fin)
# · ("langues", t) pour la feuille de choix de langue (recréée).
VIDEOS = {
    "like": dict(duree=15, scenes=[
        (0, 3.6, "bleu", None, "Nouveau&nbsp;: like les contributions", "des autres conducteurs", "like.png", []),
        (3.6, 7.6, "clair", 1, "Ouvre le fil d’activité", None, "like.png", [("tap", 60, 89, 4.7)]),
        (7.6, 11.8, "clair", 2, "Appuie sur «&nbsp;J’aime&nbsp;»", "sous une photo ou un commentaire",
         "like.png", [("zoom", 77, 71, 1.7, 7.9, 11.2), ("tap", 77, 71, 9.0)]),
        (11.8, 15, "bleu", None, "Encourage ceux qui font vivre la communauté&nbsp;!", None, None, []),
    ]),
    "photo-profil": dict(duree=15, scenes=[
        (0, 3.6, "bleu", None, "Nouveau&nbsp;: les photos de profil en grand", None, "photo-profil.png", []),
        (3.6, 8.4, "clair", 1, "Appuie sur une photo de profil", "elle s’affiche en plein écran",
         "photo-profil.png", [("tap", 26, 22, 4.6), ("zoom", 49, 51, 1.4, 5.6, 7.9)]),
        (8.4, 11.8, "clair", 2, "Ajoute la tienne&nbsp;!", "c’est elle que les autres verront en grand",
         "profil-charlie.png", [("tap", 26, 22, 9.5)]),
        (11.8, 15, "bleu", None, "Fais-toi reconnaître sur les aires&nbsp;!", None, None, []),
    ]),
    "langue": dict(duree=16, scenes=[
        (0, 3.3, "bleu", None, "Nouveau&nbsp;: l’appli dans ta langue", None, "parametres.png", []),
        (3.3, 6.3, "clair", 1, "Ouvre les Paramètres", None, "profil-charlie.png", [("tap", 85, 11, 4.4)]),
        (6.3, 9.3, "clair", 2, "Appuie sur «&nbsp;Langue de l’application&nbsp;»", None, "parametres.png", [("tap", 32, 23, 7.4)]),
        (9.3, 12.3, "clair", 3, "Choisis ta langue", None, "parametres.png", [("langues", 9.5)]),
        (12.3, 16, "bleu", None, "Sans toucher aux réglages de ton téléphone&nbsp;!", None, None, []),
    ]),
    "peage": dict(duree=15, scenes=[
        (0, 3.6, "bleu", None, "Nouveau dans le GPS Premium&nbsp;: l’alerte péage", None, "peage.png", []),
        (3.6, 7, "clair", 1, "Lance ta navigation", None, "peage.png", []),
        (7, 11.4, "clair", 2, "Une alerte avant le péage", "et tu le vois sur la carte",
         "peage.png", [("zoom", 50, 84, 1.7, 7.3, 10.9)]),
        (11.4, 15, "bleu", None, "Anticipe&nbsp;: bonne voie, badge prêt&nbsp;!", None, None, []),
    ]),
    "photos-communautaires": dict(duree=24.6, scenes=[
        (0, 4.5, "bleu", None, "Tu veux partager une photo de là où tu t’es arrêté&nbsp;?", None, "fil-photo.png", []),
        (4.5, 8.3, "clair", 1, "Ouvre la fiche de l’établissement", None, "etablissement-ajouter.png", []),
        (8.3, 12.5, "clair", 2, "Appuie sur «&nbsp;Ajouter&nbsp;»", "sur la photo", "etablissement-ajouter.png",
         [("zoom", 50, 40, 1.5, 8.6, 12.0), ("tap", 50, 40, 9.6)]),
        (12.5, 16.7, "clair", 3, "Elle apparaît dans le fil d’activité de tes amis", None, "fil-photo.png", [("zoom", 50, 46, 1.4, 13.1, 16.3)]),
        (16.7, 21.2, "clair", 4, "Et sur ton profil", "retrouve toutes les photos que tu as publiées", "profil-photos.png", [("tap", 49, 22, 17.8)]),
        (21.2, 24.6, "bleu", None, "Partage tes meilleurs spots&nbsp;!", None, None, []),
    ]),
    # Onboarding complet : profil, communauté, nouveautés (voir storyboard-onboarding.md).
    "onboarding": dict(duree=54, scenes=[
        (0, 3.5, "bleu", None, "Ton Profil Trucker", "tout ce que tu peux faire", "invite.png", []),
        (3.5, 5.7, "bleu", None, "Crée ton profil", None, None, []),
        (5.7, 9.5, "clair", 1, "Connecte-toi", None, "connexion.png", [("tap", 50, 66.8, 6.8)]),
        (9.5, 13.3, "clair", 2, "Ajoute ta photo et ta bio", None, "profil-charlie.png", [("tap", 26, 22, 10.6)]),
        (13.3, 17.1, "clair", 3, "Ajoute ton camion", None, "vehicule.png", [("tap", 50, 39.7, 14.4)]),
        (17.1, 19.3, "bleu", None, "Retrouve ta communauté", None, None, []),
        (19.3, 23.1, "clair", 4, "Ajoute tes amis", None, "trouver-routiers.png", [("tap", 75.6, 35.3, 20.4)]),
        (23.1, 26.9, "clair", 5, "Suis leur activité", None, "accueil-en-ligne.png", [("tap", 49, 47, 24.2)]),
        (26.9, 29.1, "bleu", None, "Les nouveautés", None, None, []),
        (29.1, 33.3, "clair", 6, "Partage tes photos", "depuis la fiche de l’établissement", "etablissement-ajouter.png", [("tap", 50, 40, 30.4)]),
        (33.3, 37.3, "clair", 7, "Like les contributions", None, "like.png", [("zoom", 77, 71, 1.7, 33.6, 36.8), ("tap", 77, 71, 34.7)]),
        (37.3, 41.3, "clair", 8, "Vois les photos de profil en grand", None, "photo-profil.png",
         [("tap", 26, 22, 38.3), ("zoom", 49, 51, 1.4, 39.1, 40.9)]),
        (41.3, 45.3, "clair", 9, "Choisis la langue de ton appli", None, "parametres.png", [("tap", 32, 23, 42.4)]),
        (45.3, 49.5, "clair", 10, "GPS Premium&nbsp;: l’alerte péage", None, "peage.png", [("zoom", 50, 84, 1.7, 45.8, 49.1)]),
        (49.5, 54, "bleu", None, "Ne roule plus seul&nbsp;!", None, None, []),
    ]),
    # Nouveautés GPS de la 6.5 (newsletter « Ton GPS a 3 nouveautés »), captures tirées de la newsletter.
    "recalcul": dict(duree=15, scenes=[
        (0, 3.6, "bleu", None, "Nouveau&nbsp;: un recalcul d’itinéraire plus efficace", None, "nav-rue.png", []),
        (3.6, 7.6, "clair", None, "Une sortie ratée, un détour imprévu&nbsp;?", None, "nav-rue.png", []),
        (7.6, 11.6, "clair", None, "Le GPS recalcule ton itinéraire plus vite", "c’est automatique, rien à faire",
         "nav-rue.png", [("zoom", 50, 15, 1.6, 7.9, 11.2)]),
        (11.6, 15, "bleu", None, "Mets ton appli à jour&nbsp;!", None, None, []),
    ]),
    "streetview": dict(duree=18.8, scenes=[
        (0, 3.8, "bleu", None, "Nouveau&nbsp;: vois ta destination avant d’y arriver", None, "streetview.png", []),
        (3.8, 7.8, "clair", 1, "Appuie sur le drapeau d’arrivée", None, "streetview.png",
         [("zoom", 87, 38, 1.6, 4.1, 7.4), ("tap", 87, 38, 5.2)]),
        (7.8, 11.4, "clair", 2, "Appuie sur «&nbsp;Voir dans Street View&nbsp;»", None,
         "streetview.png", [("tap", 50, 77, 8.9)]),
        # Écran recréé (streetview-simu/) : une appli de cartes s'ouvre sur le parking de destination.
        (11.4, 15.4, "clair", None, "Google Maps s’ouvre sur ta destination", "repère l’entrée avant d’arriver",
         "streetview-simu.png", [("tap", 50, 77.5, 13.2)]),
        (15.4, 18.8, "bleu", None, "Fini les tours pour trouver l’entrée&nbsp;!", None, None, []),
    ]),
    "nom-rue": dict(duree=15.2, scenes=[
        (0, 3.6, "bleu", None, "Nouveau&nbsp;: le nom de ta rue toujours affiché", None, "nav-rue.png", []),
        (3.6, 7.2, "clair", 1, "Lance ta navigation", None, "nav-rue.png", []),
        (7.2, 11.6, "clair", 2, "Le nom de la voie s’affiche en bas", "rue, quai, boulevard ou nationale",
         "nav-rue.png", [("zoom", 50, 78, 1.7, 7.5, 11.2)]),
        (11.6, 15.2, "bleu", None, "Pratique pour donner ta position&nbsp;!", None, None, []),
    ]),
    "alertes": dict(duree=17, scenes=[
        (0, 3.4, "bleu", None, "Nouveau&nbsp;: choisis tes alertes", None, "alertes-navigation.png", []),
        (3.4, 6.6, "clair", 1, "Ouvre les Paramètres", None, "profil-charlie.png", [("tap", 85, 11, 4.4)]),
        (6.6, 10, "clair", 2, "Appuie sur «&nbsp;Alertes en navigation&nbsp;»", None, "parametres-alertes.png", [("tap", 30, 83, 7.7)]),
        (10, 13.4, "clair", 3, "Coche les alertes que tu veux garder", "contrôles, accidents, dangers…",
         "alertes-navigation.png", [("tap", 88.4, 72.8, 11.0), ("coche", 88.4, 72.8, 11.3)]),
        (13.4, 17, "bleu", None, "Les autres n’apparaîtront plus en navigation&nbsp;!", None, None, []),
    ]),
    "amis-commun": dict(duree=15.6, scenes=[
        (0, 3.6, "bleu", None, "Nouveau&nbsp;: les amis en commun", None, "amis-commun-liste-fr.png", []),
        (3.6, 7.8, "clair", 1, "Ouvre le profil d’un ami", "puis appuie sur «&nbsp;amis en commun&nbsp;»", "amis-commun-profil-fr.png",
         [("zoom", 52, 34.5, 1.5, 3.9, 7.4), ("tap", 52, 34.5, 5.2)]),
        (7.8, 12, "clair", 2, "Retrouve les chauffeurs que tu connais", "un collègue croisé sur une aire, un ancien de ta boîte…",
         "amis-commun-liste-fr.png", [("zoom", 40, 45, 1.35, 8.3, 11.6)]),
        (12, 15.6, "bleu", None, "Agrandis ton réseau sur la route&nbsp;!", None, None, []),
    ]),
    # Nouveautés de décembre (captures anglaises, libellés traduits en français par traduction_ecrans.py).
    "camion-plein-ecran": dict(duree=15.6, scenes=[
        (0, 3.6, "bleu", None, "Nouveau&nbsp;: vois le camion de tes collègues en grand", None, "camion-plein-ecran-en.png", []),
        (3.6, 7.8, "clair", 1, "Ouvre le profil d’un ami", "puis appuie sur son camion", "camion-profil-en.png",
         [("zoom", 50, 46, 1.4, 3.9, 7.4), ("tap", 24, 45.5, 5.3)]),
        (7.8, 12, "clair", 2, "Son camion s’affiche en plein écran", None, "camion-plein-ecran-en.png", []),
        (12, 15.6, "bleu", None, "Vois-le de plus près&nbsp;!", None, None, []),
    ]),
    "vote-alertes": dict(duree=16, scenes=[
        (0, 3.6, "bleu", None, "Nouveau&nbsp;: des alertes plus simples en navigation", None, "alerte-vote-en.png", []),
        (3.6, 8.2, "clair", 1, "Une alerte de la communauté&nbsp;?", "dis si elle est toujours là, en un tap", "alerte-vote-en.png",
         [("zoom", 50, 80, 1.5, 3.9, 7.8), ("tap", 29, 83.5, 5.6)]),
        (8.2, 12.6, "clair", 2, "Les infos permanentes ne te demandent plus rien", "comme les freinages brusques fréquents",
         "alerte-sans-vote-en.png", [("zoom", 50, 80, 1.5, 8.5, 12.2)]),
        (12.6, 16, "bleu", None, "Moins de questions, plus de route&nbsp;!", None, None, []),
    ]),
    # Les deux nouveautés de décembre dans une seule vidéo.
    "nouveautes-decembre": dict(duree=27, scenes=[
        (0, 3.4, "bleu", None, "2 nouveautés dans ton appli&nbsp;!", None, "camion-plein-ecran-en.png", []),
        (3.4, 5.4, "bleu", None, "1. Vois le camion de tes collègues en grand", None, None, []),
        (5.4, 9.6, "clair", None, "Ouvre le profil d’un ami", "puis appuie sur son camion", "camion-profil-en.png",
         [("zoom", 50, 46, 1.4, 5.7, 9.2), ("tap", 24, 45.5, 7.1)]),
        (9.6, 13.2, "clair", None, "Son camion s’affiche en plein écran", None, "camion-plein-ecran-en.png", []),
        (13.2, 15.2, "bleu", None, "2. Des alertes plus simples en navigation", None, None, []),
        (15.2, 19.6, "clair", None, "Une alerte de la communauté&nbsp;?", "dis si elle est toujours là, en un tap", "alerte-vote-en.png",
         [("zoom", 50, 80, 1.5, 15.5, 19.2), ("tap", 29, 83.5, 17.1)]),
        (19.6, 23.8, "clair", None, "Les infos permanentes ne te demandent plus rien", "comme les freinages brusques fréquents",
         "alerte-sans-vote-en.png", [("zoom", 50, 80, 1.5, 19.9, 23.4)]),
        (23.8, 27, "bleu", None, "Mets ton appli à jour&nbsp;!", None, None, []),
    ]),
}

LANGUES = ["Français", "English", "Deutsch", "Nederlands", "Polski", "Italiano", "Español"]
CHOIX = 2  # Deutsch


def anim(*parts):
    """style="animation: ..." à partir de (nom, durée, délai[, remplissage])."""
    return "animation: " + ", ".join(
        f"{n} {d}s {'cubic-bezier(0.2, 0.9, 0.3, 1.1)' if n in ('monte', 'pop', 'feuille') else 'ease-in-out'} {t}s {r[0] if r else 'both'}"
        for n, d, t, *r in parts
    )


def actions_html(actions):
    """Taps et feuille de langues, posés sur la capture (ils suivent le zoom)."""
    html = ""
    for a in actions:
        if a[0] == "tap":
            _, x, y, t = a
            html += f'<i class="tap" style="left:{x}%; top:{y}%; {anim(("tape", 0.9, t))}"></i>'
        elif a[0] == "coche":  # case cochée qui apparaît (recréée, au style de l'app)
            _, x, y, t = a
            html += f'<i class="coche-app" style="left:{x}%; top:{y}%; {anim(("pop", 0.3, t))}">✓</i>'
        elif a[0] == "langues":
            t = a[1]
            lignes = ""
            for i, nom in enumerate(LANGUES):
                coche = ""
                if i == 0:
                    coche = f'<b class="coche" style="{anim(("efface", 0.2, t + 1.5, "forwards"))}">✓</b>'
                elif i == CHOIX:
                    coche = f'<b class="coche" style="{anim(("pop", 0.3, t + 1.5))}">✓</b>'
                lignes += f'<li><span>{nom}</span>{coche}</li>'
            y_choix = 49.5 + 7.2 * (CHOIX + 0.5)  # centre de la ligne choisie, en % de la hauteur
            html += f"""<div class="voile-ecran" style="{anim(("apparait", 0.3, t))}"></div>
        <div class="feuille" style="{anim(("feuille", 0.45, t))}">
          <p class="f-titre">Langue de l’application</p><ul>{lignes}</ul>
        </div>
        <i class="tap" style="left:40%; top:{y_choix}%; {anim(("tape", 0.9, t + 1.0))}"></i>"""
    return html


def scene_html(debut, fin, fond, num, titre, sous, image, actions, derniere, cta_texte=None, lang="fr"):
    # Chaque scène apparaît par-dessus la précédente (pas de fondu sortant, qui laisserait voir le fond).
    style = anim(("apparait", 0.25, debut)) if debut else "opacity: 1;"
    pastille = f'<span class="pastille" style="{anim(("pop", 0.4, debut + 0.1))}">{num}</span>' if num else ""
    sous_html = f'<p class="sous" style="{anim(("monte", 0.5, debut + 0.35))}">{sous}</p>' if sous else ""
    tel = ""
    if image:
        zooms = [a for a in actions if a[0] == "zoom"]
        z_style, origine = "", "50% 50%"
        if zooms:
            _, x, y, s, t1, t2 = zooms[0]
            origine = f"{x}% {y}%"
            z_style = f"--s:{s}; " + anim(("zoome", 0.6, t1, "forwards"), ("dezoome", 0.6, t2, "forwards"))
        l, h = Image.open(ICI / "assets" / image).size
        tel = f"""<div class="tel" style="aspect-ratio: {l} / {h}; {anim(("monte", 0.6, debut + 0.15))}">
        <div class="tel-zoom" style="transform-origin:{origine}; {z_style}">
          <img src="assets/{image}" alt="" />{calques(image, lang)}{actions_html(actions)}
        </div>
      </div>"""
    sans_tel = "" if image else " seul"
    # La dernière scène peut se terminer sur un bouton jaune (téléchargement sur Instagram, action dans l'interstitiel).
    cta = ""
    if derniere and cta_texte:
        cta = f'<a class="cta" style="{anim(("pop", 0.45, debut + 0.8), ("pouls", 0.9, debut + 1.6, "both"), ("pouls", 0.9, debut + 2.6, "both"))}">{cta_texte}</a>'

    return f"""  <section class="scene {fond}{sans_tel}" style="{style}">
    <div class="texte">
      {pastille}<h1 style="{anim(("monte", 0.5, debut + 0.2))}">{titre}</h1>
      {sous_html}{cta}
    </div>
    {tel}
  </section>
"""


CSS_COMMUN = """
@font-face { font-family: "Bib"; src: url("../../ma-video/assets/fonts/BIB-Bold.woff2") format("woff2"); font-weight: 700; }
@font-face { font-family: "Inter"; src: url("../../ma-video/assets/fonts/Inter-Regular.otf") format("opentype"); font-weight: 400; }
@font-face { font-family: "Inter"; src: url("../../ma-video/assets/fonts/Inter-SemiBold.otf") format("opentype"); font-weight: 600; }
@font-face { font-family: "Inter"; src: url("../../ma-video/assets/fonts/Inter-Bold.otf") format("opentype"); font-weight: 700; }
:root { --bleu: #061866; --clair: #F5F3F1; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: var(--w); height: var(--h); overflow: hidden; background: var(--bleu); }
.video { position: relative; width: var(--w); height: var(--h); overflow: hidden; font-family: "Inter", sans-serif; }
.scene { position: absolute; inset: 0; opacity: 0; }
.scene.bleu { background: var(--bleu); color: #fff; }
.scene.clair { background: var(--clair); color: var(--bleu); }
.texte { position: absolute; display: flex; flex-direction: column; }
.pastille { width: var(--pastille); height: var(--pastille); border-radius: 50%; background: var(--bleu); color: #fff;
  display: flex; align-items: center; justify-content: center; font-family: "Bib", sans-serif; font-weight: 700; font-size: calc(var(--pastille) * 0.56); }
h1 { font-family: "Bib", sans-serif; font-weight: 700; font-size: var(--titre); line-height: 1.12; text-wrap: balance; }
.sous { font-size: var(--sous); line-height: 1.3; text-wrap: balance; opacity: 0.9; }
.tel { position: absolute; overflow: hidden; border-radius: 15% / 7.5%; }
.tel-zoom { position: relative; width: 100%; height: 100%; }
.tel img { display: block; width: 100%; height: 100%; filter: drop-shadow(0 14px 28px rgba(0, 0, 0, 0.28)); }
.scene.bleu .tel img { filter: drop-shadow(0 14px 32px rgba(0, 0, 0, 0.5)); }
.tap { position: absolute; width: 13%; aspect-ratio: 1; margin: -6.5% 0 0 -6.5%; border-radius: 50%;
  border: 3px solid var(--bleu); background: rgba(255, 255, 255, 0.35); box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.8); }
/* Feuille de choix de langue (recréée, au style de l'app) */
.tel-zoom { container-type: size; }
.voile-ecran { position: absolute; left: 4.5%; right: 4.5%; top: 2.5%; bottom: 2.5%; border-radius: 9% / 4.5%; background: rgba(0, 0, 0, 0.35); }
.feuille { position: absolute; left: 4.5%; right: 4.5%; bottom: 2.5%; height: 55%; background: #fff; border-radius: 6cqw 6cqw 9% 9% / 6cqw 6cqw 4.5% 4.5%;
  padding: 5cqw 6cqw; color: #000; font-family: "Inter", sans-serif; }
.f-titre { font-weight: 700; font-size: 5cqw; color: var(--bleu); text-align: center; margin-bottom: 2cqw; }
.feuille ul { list-style: none; }
.feuille li { display: flex; justify-content: space-between; align-items: center; height: 7.2cqh; border-bottom: 1px solid #e6e6ea; font-size: 4.4cqw; font-weight: 600; }
.coche { color: var(--bleu); font-size: 5cqw; }
.coche-app { position: absolute; width: 5.2cqw; height: 5.2cqw; translate: -50% -50%; border-radius: 1cqw; background: #0a1a6b;
  color: #fff; font-style: normal; font-weight: 700; font-size: 4cqw; display: flex; align-items: center; justify-content: center; }


@keyframes apparait { from { opacity: 0; } to { opacity: 1; } }
@keyframes disparait { from { opacity: 1; } to { opacity: 0; } }
@keyframes efface { to { opacity: 0; } }
@keyframes monte { from { opacity: 0; transform: translateY(30px); } }
@keyframes pop { from { opacity: 0; transform: scale(0.3); } }
@keyframes feuille { from { transform: translateY(105%); } }
@keyframes zoome { from { transform: scale(1); } to { transform: scale(var(--s)); } }
@keyframes dezoome { from { transform: scale(var(--s)); } to { transform: scale(1); } }
@keyframes tape {
  0% { opacity: 0; transform: scale(1.7); }
  30% { opacity: 1; transform: scale(1); }
  55% { opacity: 1; transform: scale(0.8); }
  100% { opacity: 0; transform: scale(1); }
}
"""

# Fins sans téléphone : texte centré (après les règles des formats, pour les remplacer).
CSS_SEUL = """
.scene.seul .texte { inset: 0; width: auto; align-items: center; justify-content: center; text-align: center; padding: 0 var(--marge); }
.scene.seul h1 { font-size: var(--titre-fin); }
"""

# Mise en page par format. 9x16 : texte en haut, téléphone en dessous. 16x9 : texte à gauche, téléphone à droite.
FORMATS = {
    "9x16": dict(w=540, h=960, css="""
:root { --w: 540px; --h: 960px; --titre: 42px; --titre-fin: 50px; --sous: 24px; --pastille: 50px; --marge: 60px; }
/* Texte et téléphone empilés, espaces égaux en haut, entre les deux et en bas ; marges de sécurité sur les côtés. */
/* Texte plus bas qu'avant : en haut, l'interface d'Instagram ou de Facebook recouvre environ 13 % de l'écran. */
.scene:not(.seul) { display: flex; flex-direction: column; align-items: center; justify-content: space-evenly; padding: 118px 60px 40px; }
.scene:not(.seul) .texte { position: relative; align-items: center; text-align: center; gap: 12px; }
.tel { position: relative; height: 530px; flex: none; }
.cta { margin-top: 40px; padding: 0 30px; height: 64px; border-radius: 16px; background: #FFFF1A; color: #000;
  display: inline-flex; align-items: center; font-family: "Inter", sans-serif; font-weight: 700; font-size: 22px; }
@keyframes pouls { 50% { transform: scale(1.05); } }
"""),
    "16x9": dict(w=960, h=540, css="""
:root { --w: 960px; --h: 540px; --titre: 40px; --titre-fin: 50px; --sous: 22px; --pastille: 46px; --marge: 120px; }
.texte { left: 80px; width: 470px; top: 0; bottom: 0; justify-content: center; gap: 16px; }
.tel { left: 600px; top: 40px; height: 460px; }
"""),
}


def page(nom, video, fmt, cta_texte=None, lang="fr"):
    f = {**FORMATS, **FORMATS_INTER}[fmt]
    scenes = video["scenes"]
    if cta_texte is None and fmt == "9x16":
        cta_texte = "Télécharge Michelin Truckfly"  # Instagram : fin sur le bouton de téléchargement
    corps = "".join(scene_html(*s, derniere=(i == len(scenes) - 1), cta_texte=cta_texte, lang=lang) for i, s in enumerate(scenes))
    duree = video["duree"] + (1 if fmt == "9x16" else 0)  # 1 s de plus pour lire le bouton
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="UTF-8" />
<title>Tutoriel {nom} ({fmt})</title>
<style>{CSS_COMMUN}{f["css"]}{CSS_SEUL}{CSS_TRAD}</style>
</head>
<body data-duree="{duree}" data-w="{f["w"]}" data-h="{f["h"]}">
<main class="video">
{corps}</main>
</body>
</html>
"""


# Interstitiel « photos de la communauté » : 768 × 1152 (rendu ×2), 15 s, une version par langue.
# Les écrans restent ceux de l'app en français ; seuls les textes sont traduits.
FORMATS_INTER = {"2x3": dict(w=384, h=576, css="""
:root { --w: 384px; --h: 576px; --titre: 27px; --titre-fin: 32px; --sous: 15px; --pastille: 34px; --marge: 40px; }
.scene:not(.seul) { display: flex; flex-direction: column; align-items: center; justify-content: space-evenly; padding: 14px 40px; }
.scene:not(.seul) .texte { position: relative; align-items: center; text-align: center; gap: 8px; }
.tel { position: relative; height: 350px; flex: none; }
.tap { border-width: 2px; box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.8); }
.cta { margin-top: 26px; padding: 0 22px; height: 46px; border-radius: 12px; background: #FFFF1A; color: #000;
  display: inline-flex; align-items: center; font-family: "Inter", sans-serif; font-weight: 700; font-size: 16px; }
@keyframes pouls { 50% { transform: scale(1.05); } }
""")}

INTER_TEXTES = {
    "fr": ("Partage tes photos de la route&nbsp;!", "Appuie sur «&nbsp;Ajouter&nbsp;»", "sur la fiche de l’établissement",
           "Tes amis la voient dans leur fil d’activité", "Retrouve-les sur ton profil", "Partage tes meilleurs spots&nbsp;!", "Ajouter une photo"),
    "en": ("Share your photos from the road!", "Tap the photo button", "on the place’s page",
           "Your friends see it in their activity feed", "Find them all on your profile", "Share your best spots!", "Add a photo"),
    "de": ("Teile deine Fotos von unterwegs!", "Tippe auf den Foto-Button", "auf der Seite des Betriebs",
           "Deine Freunde sehen es in ihrem Aktivitäts-Feed", "Finde sie alle in deinem Profil", "Teile deine besten Spots!", "Foto hinzufügen"),
    "nl": ("Deel je foto’s van onderweg!", "Tik op de fotoknop", "op de pagina van de locatie",
           "Je vrienden zien hem in hun activiteitenfeed", "Vind ze allemaal terug op je profiel", "Deel je beste plekken!", "Foto toevoegen"),
    "pl": ("Udostępniaj zdjęcia z trasy!", "Dotknij przycisku zdjęcia", "na stronie obiektu",
           "Znajomi zobaczą je w swoim kanale aktywności", "Wszystkie znajdziesz na swoim profilu", "Pokaż swoje najlepsze miejsca!", "Dodaj zdjęcie"),
    "it": ("Condividi le tue foto dalla strada!", "Tocca il pulsante foto", "nella scheda del locale",
           "I tuoi amici la vedono nel loro feed attività", "Ritrovale tutte sul tuo profilo", "Condividi i tuoi posti migliori!", "Aggiungi una foto"),
    "es": ("¡Comparte tus fotos de la carretera!", "Toca el botón de foto", "en la ficha del establecimiento",
           "Tus amigos la ven en su feed de actividad", "Encuéntralas todas en tu perfil", "¡Comparte tus mejores sitios!", "Añadir una foto"),
}


def inter_photos(t):
    titre, appuie, fiche, amis, profil, fin, _ = t
    return dict(duree=15, scenes=[
        (0, 3.2, "bleu", None, titre, None, "fil-photo.png", []),
        (3.2, 6.6, "clair", 1, appuie, fiche, "etablissement-ajouter.png", [("zoom", 50, 40, 1.5, 3.5, 6.2), ("tap", 50, 40, 4.4)]),
        (6.6, 10.4, "clair", 2, amis, None, "fil-photo.png", [("zoom", 50, 46, 1.4, 7.1, 10.0)]),
        (10.4, 13.2, "clair", 3, profil, None, "profil-photos.png", [("tap", 49, 22, 11.3)]),
        (13.2, 15, "bleu", None, fin, None, None, []),
    ])


# Interstitiel Street View (6.5) : même format, 15 s, 7 langues. Libellés des boutons repris des captures traduites.
INTER_SV = {
    "fr": ("Vois ta destination avant d’y arriver&nbsp;!", "Appuie sur le drapeau d’arrivée", "Appuie sur «&nbsp;Voir dans Street View&nbsp;»",
           "Google Maps s’ouvre sur ta destination", "Fini les tours pour trouver l’entrée&nbsp;!", "Lancer mon GPS"),
    "en": ("See your destination before you arrive!", "Tap the finish flag", "Tap “View in Street View”",
           "Google Maps opens on your destination", "No more circling to find the entrance!", "Start my GPS"),
    "de": ("Sieh dein Ziel, bevor du ankommst!", "Tippe auf die Zielflagge", "Tippe auf „In Street View ansehen“",
           "Google Maps öffnet sich an deinem Ziel", "Kein Suchen mehr nach der Einfahrt!", "GPS starten"),
    "nl": ("Bekijk je bestemming voordat je aankomt!", "Tik op de finishvlag", "Tik op „Bekijken in Street View”",
           "Google Maps opent op je bestemming", "Geen rondjes meer om de ingang te vinden!", "Mijn GPS starten"),
    "pl": ("Zobacz cel, zanim dojedziesz!", "Dotknij flagi mety", "Dotknij „Zobacz w Street View”",
           "Google Maps otworzy się w miejscu docelowym", "Koniec z szukaniem wjazdu!", "Uruchom GPS"),
    "it": ("Guarda la destinazione prima di arrivare!", "Tocca la bandiera d’arrivo", "Tocca «&nbsp;Visualizza in Street View&nbsp;»",
           "Google Maps si apre sulla tua destinazione", "Basta giri per trovare l’ingresso!", "Avvia il mio GPS"),
    "es": ("¡Mira tu destino antes de llegar!", "Toca la bandera de llegada", "Toca «&nbsp;Ver en Street View&nbsp;»",
           "Google Maps se abre en tu destino", "¡Se acabaron las vueltas para encontrar la entrada!", "Iniciar mi GPS"),
}


def inter_streetview(t, lang):
    titre, drapeau, bouton, ouvre, fin, _ = t
    simu = "streetview-simu.png" if lang == "fr" else f"streetview-simu-{lang}.png"
    return dict(duree=15, scenes=[
        (0, 3.2, "bleu", None, titre, None, "streetview.png", []),
        (3.2, 6.6, "clair", 1, drapeau, None, "streetview.png", [("zoom", 87, 38, 1.6, 3.5, 6.2), ("tap", 87, 38, 4.4)]),
        (6.6, 9.8, "clair", 2, bouton, None, "streetview.png", [("tap", 50, 77, 7.6)]),
        (9.8, 13.2, "clair", 3, ouvre, None, simu, [("tap", 50, 77.5, 11.2)]),
        (13.2, 15, "bleu", None, fin, None, None, []),
    ])


# Interstitiel Alertes en navigation (6.5) : 15 s, 7 langues. Noms des menus repris des captures traduites.
INTER_AL = {
    "fr": ("Choisis tes alertes en navigation&nbsp;!", "Ouvre les Paramètres", "puis «&nbsp;Alertes en navigation&nbsp;»",
           "Coche les alertes que tu veux garder", "contrôles, accidents, dangers…", "Les autres n’apparaîtront plus&nbsp;!", "Régler mes alertes"),
    "en": ("Choose your navigation alerts!", "Open Settings", "then “Navigation alerts”",
           "Tick the alerts you want to keep", "police, accidents, hazards…", "The others won’t show anymore!", "Set my alerts"),
    "de": ("Wähle deine Navigationswarnungen!", "Öffne die Einstellungen", "dann „Navigationswarnungen“",
           "Hake die Warnungen an, die du behalten willst", "Kontrollen, Unfälle, Gefahren…", "Die anderen werden nicht mehr angezeigt!", "Warnungen einstellen"),
    "nl": ("Kies je meldingen tijdens navigatie!", "Open Instellingen", "dan „Meldingen tijdens navigatie”",
           "Vink de meldingen aan die je wilt houden", "controles, ongevallen, gevaren…", "De andere verschijnen niet meer!", "Mijn meldingen instellen"),
    "pl": ("Wybierz alerty w nawigacji!", "Otwórz Ustawienia", "potem „Alerty w nawigacji”",
           "Zaznacz alerty, które chcesz zachować", "kontrole, wypadki, zagrożenia…", "Pozostałe przestaną się wyświetlać!", "Ustaw alerty"),
    "it": ("Scegli i tuoi avvisi di navigazione!", "Apri le Impostazioni", "poi «&nbsp;Avvisi durante la navigazione&nbsp;»",
           "Spunta gli avvisi che vuoi tenere", "controlli, incidenti, pericoli…", "Gli altri non appariranno più!", "Imposta i miei avvisi"),
    "es": ("¡Elige tus alertas de navegación!", "Abre los Ajustes", "luego «&nbsp;Alertas durante la navegación&nbsp;»",
           "Marca las alertas que quieres mantener", "controles, accidentes, peligros…", "¡Las demás ya no aparecerán!", "Ajustar mis alertas"),
}


def inter_alertes(t):
    titre, ouvre, puis, coche, exemples, fin, _ = t
    return dict(duree=15, scenes=[
        (0, 3.2, "bleu", None, titre, None, "alertes-navigation.png", []),
        (3.2, 7.4, "clair", 1, ouvre, puis, "parametres-alertes.png", [("tap", 30, 83, 5.0)]),
        (7.4, 11.8, "clair", 2, coche, exemples, "alertes-navigation.png", [("tap", 88.4, 72.8, 8.6), ("coche", 88.4, 72.8, 8.9)]),
        (11.8, 15, "bleu", None, fin, None, None, []),
    ])


# Interstitiel Amis en commun : captures envoyées en FR, EN, NL, ES, IT ; DE et PL reprennent les captures anglaises.
INTER_AC = {
    "fr": ("Agrandis ton réseau grâce aux amis en commun&nbsp;!", "Ouvre le profil d’un ami", "puis appuie sur «&nbsp;amis en commun&nbsp;»",
           "Retrouve les chauffeurs que tu connais", "un collègue croisé sur une aire, un ancien de ta boîte…", "Agrandis ton réseau sur la route&nbsp;!", "Voir mes amis"),
    "en": ("Grow your network with mutual friends!", "Open a friend’s profile", "then tap “mutual friends”",
           "Find drivers you know", "a colleague met at a rest area, a former coworker…", "Grow your network on the road!", "See my friends"),
    "de": ("Erweitere dein Netzwerk mit gemeinsamen Freunden!", "Öffne das Profil eines Freundes", "dann tippe auf „gemeinsame Freunde“",
           "Finde Fahrer, die du kennst", "ein Kollege vom Rastplatz, ein früherer Kollege…", "Erweitere dein Netzwerk unterwegs!", "Meine Freunde ansehen"),
    "nl": ("Vergroot je netwerk met gemeenschappelijke vrienden!", "Open het profiel van een vriend", "tik dan op „gemeenschappelijke vrienden”",
           "Vind chauffeurs die je kent", "een collega van een parkeerplaats, een oud-collega…", "Vergroot je netwerk onderweg!", "Mijn vrienden bekijken"),
    "pl": ("Poszerz sieć dzięki wspólnym znajomym!", "Otwórz profil znajomego", "potem dotknij „wspólni znajomi”",
           "Znajdź kierowców, których znasz", "kolega z parkingu, były współpracownik…", "Poszerz swoją sieć na trasie!", "Zobacz znajomych"),
    "it": ("Allarga la tua rete con gli amici in comune!", "Apri il profilo di un amico", "poi tocca «&nbsp;amici in comune&nbsp;»",
           "Ritrova i camionisti che conosci", "un collega incontrato in un’area di sosta, un ex collega…", "Allarga la tua rete sulla strada!", "Vedi i miei amici"),
    "es": ("¡Amplía tu red con los amigos en común!", "Abre el perfil de un amigo", "luego toca «&nbsp;amigos en común&nbsp;»",
           "Encuentra a los conductores que conoces", "un compañero visto en un área, un excompañero…", "¡Amplía tu red en la carretera!", "Ver mis amigos"),
}
CAPTURES_AC = {"fr": "fr", "en": "en", "nl": "nl", "es": "es", "it": "it", "de": "en", "pl": "en"}


def inter_amis_commun(t, lang):
    titre, ouvre, puis, retrouve, exemple, fin, _ = t
    c = CAPTURES_AC[lang]
    x, y = (60, 33) if c == "nl" else (52, 34.5)  # lien « amis en commun », plus long en néerlandais
    return dict(duree=15, scenes=[
        (0, 3.2, "bleu", None, titre, None, f"amis-commun-liste-{c}.png", []),
        (3.2, 7.4, "clair", 1, ouvre, puis, f"amis-commun-profil-{c}.png", [("zoom", x, y, 1.5, 3.5, 7.0), ("tap", x, y, 4.8)]),
        (7.4, 11.8, "clair", 2, retrouve, exemple, f"amis-commun-liste-{c}.png", [("zoom", 40, 45, 1.35, 7.9, 11.4)]),
        (11.8, 15, "bleu", None, fin, None, None, []),
    ])


if __name__ == "__main__":
  for lang, t in INTER_AC.items():
    (ICI / f"inter-amis-commun-{lang}-2x3.html").write_text(page(f"inter-amis-commun-{lang}", inter_amis_commun(t, lang), "2x3", cta_texte=t[6], lang=lang))
  for lang, t in INTER_AL.items():
    (ICI / f"inter-alertes-{lang}-2x3.html").write_text(page(f"inter-alertes-{lang}", inter_alertes(t), "2x3", cta_texte=t[6], lang=lang))
  for lang, t in INTER_SV.items():
    (ICI / f"inter-streetview-{lang}-2x3.html").write_text(page(f"inter-streetview-{lang}", inter_streetview(t, lang), "2x3", cta_texte=t[5], lang=lang))
  for lang, t in INTER_TEXTES.items():
    (ICI / f"inter-photos-{lang}-2x3.html").write_text(page(f"inter-photos-{lang}", inter_photos(t), "2x3", cta_texte=t[6], lang=lang))
  for nom, video in VIDEOS.items():
    for fmt in FORMATS:
        (ICI / f"{nom}-{fmt}.html").write_text(page(nom, video, fmt))
  print("pages :", ", ".join(f"{n}-{f}" for n in VIDEOS for f in FORMATS))

"""Newsletter Owner décembre 2026 (envoi 18/12, FR, vous). Base : code Brevo de novembre collé par Louna.
Sujets : merci pour 2026, Street View (entrée visible avant d'arriver), dernier rappel fermeture/horaires des fêtes, amis en commun."""
import copy, re, uuid, yaml
from pathlib import Path
D = Path(__file__).parent
src = yaml.safe_load(open(D / "template_user.yaml"))
R = src["body"]["content"][0]["content"]
def it(i): return R[i]["content"][0]["content"]
NB = "&nbsp;"
BLK = 'style="color: rgb(0, 0, 0);"'; WH = 'style="color: rgb(255, 255, 255);"'; BL = 'style="color: rgb(6, 24, 102);"'
def P(t, st=BLK): return f'<p><span {st}>{t}</span></p>'
BR = "<p><br></p>"
FAQ = "https://faq.truckfly.com/hc/fr/categories/360006219672-FAQ-pour-les-propri%C3%A9taires-d-%C3%A9tablissement"
LOGIN = "https://truckfly.com/owner/login?utm_source=brevo&utm_medium=newsletter"
BLOG = "https://www.truckfly.com/blog/fr/navigation-poids-lourds/nouveaut%C3%A9s-fonctionnalit%C3%A9s/nouveautes-michelin-truckfly-street-view-amis-en-commun-alertes/"
IMG = "https://img.mailinblue.com/4222425/images/content_library/original/"
def btn(b, label, href, color="rgb(0, 0, 0)"):
    h = f'<p><span style="color: {color};"><strong>{label}</strong></span></p>'
    b["text"] = h; b["content"]["text"] = h; b["content"]["href"] = href
    b["layout"]["default"]["data-href"] = href; b["layout"]["default"]["data-placeholder-href"] = href
def levier(t):
    return (f'<p><strong><span style="background-color: rgb(228, 234, 242); color: rgb(6, 24, 102);">Votre levier' + NB + ':</span></strong>'
            f'<span style="color: rgb(6, 24, 102); background-color: rgb(228, 234, 242);">' + NB + t + '</span></p>')

titles = [r.get("title") for r in R]
assert titles[3:10] == ["Section", "Section", "Style 2", "Section", "section", "Section", "Séparateur"], titles

# Objet
src["subject"] = "Merci pour 2026, et un dernier conseil avant les fêtes"

# Intro
it(3)[1]["content"] = (P("L’année 2026 touche à sa fin. Merci de faire confiance à Michelin Truckfly pour accueillir et informer les routiers tout au long de l’année.")
    + BR + P("Grâce à vos fiches, vos photos et vos horaires à jour, les routiers savent où ils pourront <strong>manger, se doucher et dormir</strong> avant même de prendre la route.")
    + BR + P("Ce mois-ci, deux nouveautés de l’appli qui concernent directement votre établissement, et un dernier rappel avant les fêtes."))

# Au programme
items = ["Nouveau" + NB + ": les routiers voient votre entrée avant d’arriver",
         "Dernier rappel" + NB + ": fermé ou ouvert pendant les fêtes" + NB + "?",
         "Nouveau" + NB + ": les amis en commun"]
h = f'<p><span {BL}><strong>Au programme' + NB + ':' + NB + '</strong></span></p><p><span {BL}><strong><br></strong></span></p>'
for n, t in enumerate(items, 1):
    h += f'<p><span {BL}><strong>{n}.' + NB + f'</strong><strong>{t}</strong></span></p>' + (f'<p><span {BL}><br></span></p>' if n < len(items) else "")
it(4)[0]["content"] = h

# 1. Street View (section blanche)
s = it(5)
fermeture_img = copy.deepcopy(s[4])  # image fermeture temporaire, réutilisée dans le rappel
s[0]["content"] = f'<p><span {WH}><strong>Nouveau dans l’appli</strong></span></p>'
s[1]["content"] = f'<h2 class="default-heading2"><span {BL}>Les routiers voient votre entrée avant d’arriver</span></h2>'
s[2]["content"] = (P("Avec le nouveau bouton <strong>Street View</strong> du GPS Premium Michelin Truckfly, les routiers voient à quoi ressemble leur destination avant d’arriver.")
    + BR + P("Il leur suffit d’appuyer sur le drapeau d’arrivée de l’itinéraire, puis sur «" + NB + "Voir en Street View" + NB + "»" + NB + ": Google Maps s’ouvre directement sur l’adresse.")
    + BR + P("<strong>Pour vous, c’est un vrai plus" + NB + ":</strong> les routiers repèrent votre entrée et votre parking avant d’arriver, et l’accès à votre établissement est plus simple."))
s[3]["content"] = levier("vérifiez que l’adresse de votre fiche est exacte. Si votre établissement n’apparaît pas au bon endroit sur la carte, répondez simplement à cet e-mail pour nous le signaler.")
s[4]["content"] = {"href": BLOG, "src": IMG + "6afc6784492ee872f8d07fe9.png"}
s[4]["layout"]["default"].update({"canvas-height": "428px", "width": "38%"})
s[4]["layout"]["default"].pop("imgSize", None)
btn(s[5], "Je vérifie ma fiche", LOGIN); s[5]["content"]["title"] = "Espace Propriétaire Michelin Truckfly"

# 2. Dernier rappel (fond bleu)
s = it(6)
s[0]["content"] = f'<p><span {WH}><strong>Dernier rappel</strong></span></p>'
s[0]["layout"]["default"]["width"] = "30%"
s[1]["content"] = f'<h2 class="default-heading2"><span style="color:rgb(255, 255, 255);font-size:24px">Fermé ou ouvert pendant les fêtes' + NB + '? Prévenez les routiers</span></h2>'
W = lambda t: f'<p class="default"><span {WH}>{t}</span></p>'
s[2]["content"] = (W("<strong>Vous fermez" + NB + "?</strong> Déclarez vos dates avec la <strong>fermeture temporaire</strong> avant le 24 décembre. Pendant votre fermeture, le marqueur de votre établissement devient transparent sur la carte et un message en rouge apparaît sur votre fiche.")
    + '<p class="default"><br></p>'
    + W("<strong>Vous restez ouvert" + NB + "?</strong> Indiquez vos horaires spéciaux dans votre description" + NB + ": c’est un vrai atout pour les routiers qui cherchent un repas chaud ou une douche le 24 ou le 31 décembre.")
    + '<p class="default"><br></p>'
    + W("<strong>Comment faire" + NB + ":</strong> dans votre espace propriétaire, cliquez sur «" + NB + "Mes horaires d’ouverture" + NB + "», puis remplissez «" + NB + "Ma fermeture temporaire" + NB + "»."))
fermeture_img["id"] = str(uuid.uuid4())
s.insert(3, fermeture_img)
btn(s[4], "Je mets à jour ma fiche", LOGIN)

# 3. Amis en commun (section blanche)
s = it(7)
s[1]["content"] = f'<h2 class="default-heading2"><span {BL}>Les routiers voient leurs amis en commun</span></h2>'
s[2]["content"] = ('<p class="default"><span ' + BLK + '>Dans l’appli Michelin Truckfly, les routiers voient maintenant les <strong>amis qu’ils ont en commun</strong> avec leurs contacts. Ils retrouvent plus facilement les chauffeurs qu’ils connaissent et agrandissent leur réseau sur la route.</span></p>'
    + '<p class="default"><br></p>'
    + '<p class="default"><span ' + BLK + '><strong>Pour vous, c’est plus de bouche-à-oreille' + NB + ':</strong> dans un réseau de routiers plus soudé, les bonnes adresses circulent plus facilement entre amis.</span></p>'
    + '<p class="default"><br></p>'
    + '<p class="default"><span ' + BLK + '><strong>Votre levier' + NB + ':</strong> invitez vos clients routiers satisfaits à laisser un avis avec une photo. Une bonne expérience se partage.</span></p>')
s[3]["content"] = {"href": BLOG, "src": IMG + "6afec80b492ee872f8d11e02.png"}
s[3]["layout"]["default"].update({"canvas-height": "491px", "width": "90%"})
s[3]["layout"]["320px"].update({"width": "100%"})

# Clôture
it(9)[1]["content"] = (BR + P("Toute l’équipe Michelin Truckfly vous souhaite, à vous et à vos équipes, de très belles fêtes de fin d’année et une excellente année 2027" + NB + "!")
    + BR + P(f'Une question sur votre fiche ou sur la fermeture temporaire' + NB + f'? <a href="{FAQ}" target="_blank" style="color: rgb(0, 146, 255); text-decoration: underline;">Notre FAQ propriétaires</a> est faite pour ça. Et si vous ne trouvez pas votre réponse, on est là' + NB + ': répondez simplement à cet e-mail.')
    + BR + P("À très vite,") + P("<br><strong>La Team Michelin Truckfly</strong>"))

# Retirer « Votre fiche aux couleurs de Noël » (déjà envoyé en novembre)
del R[8]

out = yaml.safe_dump(src, allow_unicode=True, sort_keys=False, width=10**9)
ids = re.findall(r"^\s*id: (\S+)", out, re.M); assert len(ids) == len(set(ids))
assert "MICHELIN" not in out and "liker" not in out
(D / "template_final.txt").write_text(out)
print("ok", len(R), "rows")

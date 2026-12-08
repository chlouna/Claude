"""Trucker décembre 2026 (envoi 18/12, FR IT ES EN NL, tutoiement).
Base : code Brevo de novembre. Sujets : merci 2026, Michelin Truckfly Awards (laisser un avis avant le 31/12),
la question des Truckers (résultats + nouvelle question, repris de la B2B au tutoiement), meilleurs contributeurs, mot de la route."""
import copy, re, uuid, yaml
from pathlib import Path
D = Path(__file__).parent
src = yaml.safe_load(open(D / "template_user.yaml"))
R = src["body"]["content"][0]["content"]
b2b = yaml.safe_load(open(D / "../../b2b/2026-12/template_final_v8.txt"))
NB = "&nbsp;"
APP = "https://truckflyapp.onelink.me/2ysq/r4vkfd60"
IMG = "https://img.mailinblue.com/4222425/images/content_library/original/"
AWARDS_IMG = IMG + "6b12879fb4d1651e839abd0c.png"

def lang(r):
    c = r.get("condition", "")
    if "\"EN\"" in c: return "EN"
    for l in ("FR", "IT", "ES", "NL"):
        if f'"{l}"' in c: return l
def items(r): return r["content"][0]["content"]
def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
def btn(b, label, href):
    h = f'<p><strong><span style="color: rgb(0, 0, 0);">{label}</span></strong></p>'
    b["text"] = h; b["content"]["text"] = h; b["content"]["href"] = href

BLK = 'style="color: rgb(0, 0, 0);"'
WH = 'style="color: rgb(255, 255, 255);"'
def P(t, st=BLK): return f'<p><span {st}>{t}</span></p>'
BR = "<p><br></p>"

# ---------- Objet ----------
src["subject"] = ('{% if "FR" in contact.LANG %}Merci pour 2026' + ' ' + '! Aide tes arrêts préférés à gagner 🏆'
    '{% elif "ES" in contact.LANG %}¡Gracias por 2026! Ayuda a tus paradas favoritas a ganar 🏆'
    '{% elif "IT" in contact.LANG %}Grazie per il 2026! Aiuta le tue soste preferite a vincere 🏆'
    '{% elif "NL" in contact.LANG %}Bedankt voor 2026! Help je favoriete stops winnen 🏆'
    '{% else %}Thanks for 2026! Help your favourite stops win 🏆{% endif %}')

# ---------- Intro ----------
INTRO = {
"FR": [f"<strong>2026 touche à sa fin, et c’est grâce à toi que la communauté Michelin Truckfly est aussi vivante.</strong> Chaque avis, chaque photo et chaque alerte aide des milliers de collègues à mieux rouler. Merci" + NB + "!",
       "Ce mois-ci, découvre <strong>comment aider tes arrêts préférés à décrocher le Michelin Truckfly Awards, les résultats de la question des Truckers et les meilleurs contributeurs du mois.</strong>",
       "<strong>Toute l’équipe te souhaite de belles fêtes et une excellente année 2027" + NB + "!</strong>"],
"IT": ["<strong>Il 2026 volge al termine, ed è grazie a te che la community Michelin Truckfly è così viva.</strong> Ogni recensione, ogni foto e ogni segnalazione aiuta migliaia di colleghi a viaggiare meglio. Grazie!",
       "Questo mese scopri <strong>come aiutare le tue soste preferite a vincere il Michelin Truckfly Awards, i risultati della domanda dei Truckers e i migliori contributori del mese.</strong>",
       "<strong>Tutto il team ti augura buone feste e un ottimo 2027!</strong>"],
"ES": ["<strong>2026 llega a su fin, y gracias a ti la comunidad Michelin Truckfly está tan viva.</strong> Cada opinión, cada foto y cada aviso ayuda a miles de compañeros a circular mejor. ¡Gracias!",
       "Este mes descubre <strong>cómo ayudar a tus paradas favoritas a ganar el Michelin Truckfly Awards, los resultados de la pregunta de los Truckers y a los mejores colaboradores del mes.</strong>",
       "<strong>¡Todo el equipo te desea felices fiestas y un excelente 2027!</strong>"],
"EN": ["<strong>2026 is coming to an end, and it’s thanks to you that the Michelin Truckfly community is so alive.</strong> Every review, photo and alert helps thousands of fellow drivers on the road. Thank you!",
       "This month, find out <strong>how to help your favourite stops win a Michelin Truckfly Award, the results of the Truckers’ question and this month’s top contributors.</strong>",
       "<strong>The whole team wishes you happy holidays and a great 2027!</strong>"],
"NL": ["<strong>2026 loopt ten einde, en dankzij jou is de Michelin Truckfly community zo levendig.</strong> Elke review, elke foto en elke melding helpt duizenden collega’s onderweg. Bedankt!",
       "Deze maand ontdek je <strong>hoe je je favoriete stops helpt een Michelin Truckfly Award te winnen, de resultaten van de vraag van de Truckers en de topbijdragers van de maand.</strong>",
       "<strong>Het hele team wenst je fijne feestdagen en een top 2027!</strong>"],
}
for r in R[2:7]:
    items(r)[0]["content"] = BR.join(P(t) for t in INTRO[lang(r)])

# ---------- 1. Michelin Truckfly Awards (ex-section GPS, fond bleu) ----------
AW = {
"FR": ("1. Michelin Truckfly Awards" + NB + ": aide tes arrêts préférés",
       ["<strong>Le savais-tu" + NB + "?</strong>",
        "Chaque année, Michelin Truckfly récompense les établissements préférés des routiers avec un <strong>certificat officiel</strong> et un <strong>autocollant</strong> pour leur porte d’entrée.",
        "Pour le recevoir, un restaurant, une station-service ou une station de lavage doit notamment avoir au moins <strong>30 commentaires</strong> et une note d’au moins <strong>4/5 le 31 décembre à 23" + NB + "h" + NB + "59</strong>.",
        "<strong>Ton resto ou ta station préférée le mérite" + NB + "?</strong> Laisse-lui un avis avant le 31 décembre" + NB + ": c’est ta façon de dire merci à ceux qui t’accueillent toute l’année."],
       "Je laisse un avis"),
"IT": ("1. Michelin Truckfly Awards: aiuta le tue soste preferite",
       ["<strong>Lo sapevi?</strong>",
        "Ogni anno, Michelin Truckfly premia le strutture preferite dagli autisti con un <strong>certificato ufficiale</strong> e un <strong>adesivo</strong> per la porta d’ingresso.",
        "Per riceverlo, un ristorante, un distributore o un autolavaggio deve avere, tra l’altro, almeno <strong>30 commenti</strong> e una valutazione di almeno <strong>4/5 il 31 dicembre alle 23:59</strong>.",
        "<strong>Il tuo ristorante o distributore preferito se lo merita?</strong> Lasciagli una recensione entro il 31 dicembre: è il tuo modo di ringraziare chi ti accoglie tutto l’anno."],
       "Lascio una recensione"),
"ES": ("1. Michelin Truckfly Awards: ayuda a tus paradas favoritas",
       ["<strong>¿Lo sabías?</strong>",
        "Cada año, Michelin Truckfly premia a los establecimientos favoritos de los camioneros con un <strong>certificado oficial</strong> y una <strong>pegatina</strong> para su puerta de entrada.",
        "Para recibirlo, un restaurante, una gasolinera o un túnel de lavado debe tener, entre otros requisitos, al menos <strong>30 comentarios</strong> y una nota de al menos <strong>4/5 el 31 de diciembre a las 23:59</strong>.",
        "<strong>¿Tu restaurante o tu gasolinera favorita se lo merece?</strong> Déjale una opinión antes del 31 de diciembre: es tu forma de dar las gracias a quienes te reciben todo el año."],
       "Dejo mi opinión"),
"EN": ("1. Michelin Truckfly Awards: help your favourite stops",
       ["<strong>Did you know?</strong>",
        "Every year, Michelin Truckfly rewards drivers’ favourite places with an <strong>official certificate</strong> and a <strong>sticker</strong> for their front door.",
        "To get it, a restaurant, fuel station or truck wash needs, among other criteria, at least <strong>30 comments</strong> and a rating of at least <strong>4/5 on 31 December at 23:59</strong>.",
        "<strong>Does your favourite restaurant or fuel station deserve it?</strong> Leave it a review before 31 December: it’s your way of saying thanks to the people who welcome you all year round."],
       "Leave a review"),
"NL": ("1. Michelin Truckfly Awards: help je favoriete stops",
       ["<strong>Wist je dat?</strong>",
        "Elk jaar beloont Michelin Truckfly de favoriete locaties van chauffeurs met een <strong>officieel certificaat</strong> en een <strong>sticker</strong> voor hun voordeur.",
        "Om het te krijgen, moet een restaurant, tankstation of truckwash onder meer minstens <strong>30 reacties</strong> en een score van minstens <strong>4/5 op 31 december om 23.59 uur</strong> hebben.",
        "<strong>Verdient jouw favoriete restaurant of tankstation het?</strong> Laat vóór 31 december een review achter: zo bedank je wie je het hele jaar door ontvangt."],
       "Ik laat een review achter"),
}
for r in R[12:17]:
    t, paras, label = AW[lang(r)]
    s = items(r)
    s[0]["content"] = f'<h2 class="default-heading2"><span style="color:rgb(255, 255, 255);"><strong>{t}</strong></span></h2><p><br></p>'
    s[1]["content"] = BR.join(P(x, WH) for x in paras)
    s[2]["content"] = {"href": APP, "src": AWARDS_IMG}
    s[2]["layout"]["default"].update({"canvas-height": "396px", "width": "100%", "type": "absoluteLink"})
    btn(s[3], label, APP)

# ---------- 2. La question des Truckers (ex-section code promo, fond blanc) ----------
poll = {}
for x in walk(b2b):
    c = x.get("content")
    if x.get("type") == "raw-html" and isinstance(c, str) and ("BLOC RÉSULTATS SONDAGE" in c or "BLOC TEASER" in c):
        k = "res" if "RÉSULTATS" in c else "tea"
        poll[(lang(x), k)] = x
assert len(poll) == 10, poll.keys()
TU = {  # B2B vouvoie en FR, IT, NL : passage au tutoiement
"FR": [("selon vous", "selon toi")],  # les % ont déjà l’espace insécable (B2B v8)
"IT": [("secondo Lei", "secondo te")],
"NL": [("volgens u", "volgens jou"), ("ontdekt u de resultaten en kunt u", "ontdek je de resultaten en kun je")],
"ES": [], "EN": [],
}
QT = {"FR": "2. La question des Truckers", "IT": "2. La domanda dei Truckers", "ES": "2. La pregunta de los Truckers",
      "EN": "2. The Truckers’ question", "NL": "2. De vraag van de Truckers"}
for r in R[17:22]:
    l = lang(r); s = items(r)
    s[0]["content"] = f'<h2 class="default-heading2"><span style="vertical-align:baseline;font-size:32px;color:rgb(0, 0, 0);">{QT[l]}</span></h2>'
    new = [s[0]]
    for k in ("res", "tea"):
        b = copy.deepcopy(poll[(l, k)]); b.pop("condition", None); b["id"] = str(uuid.uuid4())
        for a, z in TU[l]:
            b["content"] = b["content"].replace(a, z)
        new.append(b)
    r["content"][0]["content"] = new
    r["condition"] = r["condition"]  # inchangée

# ---------- Ancienne section 3 (fêtes, novembre) : supprimée ----------
del R[22:27]

# ---------- Meilleurs contributeurs : mois de décembre ----------
MOIS = {"FR": ("de novembre", "de décembre"), "IT": ("di novembre", "di dicembre"), "ES": ("de noviembre", "de diciembre"),
        "EN": ("of November", "of December"), "NL": ("van november", "van december")}
for r in R[22:27]:
    a, z = MOIS[lang(r)]; t = items(r)[0]
    assert a in t["content"], lang(r); t["content"] = t["content"].replace(a, z)

# ---------- Mot de la route ----------
MOT = {
"FR": ("Le mot de la route", ["Merci d’avoir roulé avec nous en 2026. Grâce à tes avis, tes photos et tes alertes, la communauté Michelin Truckfly aide chaque jour des milliers de conducteurs.",
        "Que tu sois sur la route ou à la maison pendant les fêtes, prends soin de toi.", "<strong>Joyeuses fêtes et bonne route en 2027" + NB + "!</strong>"]),
"IT": ("Il messaggio della strada", ["Grazie per aver viaggiato con noi nel 2026. Grazie alle tue recensioni, foto e segnalazioni, la community Michelin Truckfly aiuta ogni giorno migliaia di autisti.",
        "Che tu sia in viaggio o a casa durante le feste, prenditi cura di te.", "<strong>Buone feste e buon viaggio nel 2027!</strong>"]),
"ES": ("El mensaje de la carretera", ["Gracias por recorrer 2026 con nosotros. Gracias a tus opiniones, fotos y avisos, la comunidad Michelin Truckfly ayuda cada día a miles de camioneros.",
        "Estés en la carretera o en casa durante las fiestas, cuídate mucho.", "<strong>¡Felices fiestas y buen viaje en 2027!</strong>"]),
"EN": ("A word from the road", ["Thank you for being on the road with us in 2026. Thanks to your reviews, photos and alerts, the Michelin Truckfly community helps thousands of drivers every day.",
        "Whether you’re on the road or at home over the holidays, take care of yourself.", "<strong>Happy holidays and safe travels in 2027!</strong>"]),
"NL": ("Een woord van de weg", ["Bedankt dat je in 2026 met ons onderweg was. Dankzij jouw reviews, foto’s en meldingen helpt de Michelin Truckfly community elke dag duizenden chauffeurs.",
        "Of je nu onderweg bent of thuis tijdens de feestdagen: pas goed op jezelf.", "<strong>Fijne feestdagen en goede reis in 2027!</strong>"]),
}
for r in R[27:32]:
    t, ps = MOT[lang(r)]
    items(r)[0]["content"] = f'<h2 class="default-heading2"><span {BLK}>{t}</span></h2>' + BR + BR.join(P(x) for x in ps)

out = yaml.safe_dump(src, allow_unicode=True, sort_keys=False, width=10**9)
ids = re.findall(r"^\s*id: (\S+)", out, re.M); assert len(ids) == len(set(ids))
assert "MICHELIN" not in out and "Black Friday" not in out.split("subject")[1][:400]
(D / "template_final.txt").write_text(out)
print("ok", len(R), "rows")

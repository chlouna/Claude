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
src["subject"] = ('{% if "FR" in contact.LANG %}🎄 Joyeuses fêtes et merci pour 2026' + '\u00a0' + '!'
    '{% elif "ES" in contact.LANG %}🎄 ¡Felices fiestas y gracias por 2026!'
    '{% elif "IT" in contact.LANG %}🎄 Buone feste e grazie per il 2026!'
    '{% elif "NL" in contact.LANG %}🎄 Fijne feestdagen en bedankt voor 2026!'
    '{% else %}🎄 Happy holidays and thanks for 2026!{% endif %}')

# ---------- Intro ----------
INTRO = {
"FR": ["<strong>🎄 Joyeuses fêtes de la part de toute l’équipe Michelin Truckfly" + NB + "!</strong>",
       "Merci d’avoir roulé avec nous en 2026. Chaque avis, chaque photo et chaque alerte que tu partages aide des milliers de collègues sur la route.",
       "Que tu passes les fêtes au volant ou en famille, on te souhaite de beaux moments, du repos bien mérité et <strong>une excellente année 2027" + NB + "!</strong>",
       "Et avant de souffler, découvre comment aider tes arrêts préférés à décrocher le Michelin Truckfly Awards, notre astuce pour repérer les arrêts fermés pendant les fêtes et les meilleurs contributeurs du mois."],
"IT": ["<strong>🎄 Buone feste da tutto il team Michelin Truckfly!</strong>",
       "Grazie per aver viaggiato con noi nel 2026. Ogni recensione, ogni foto e ogni segnalazione che condividi aiuta migliaia di colleghi su strada.",
       "Che tu passi le feste al volante o in famiglia, ti auguriamo bei momenti, un meritato riposo e <strong>un ottimo 2027!</strong>",
       "E prima di staccare, scopri come aiutare le tue soste preferite a vincere il Michelin Truckfly Awards, il nostro consiglio per individuare le soste chiuse durante le feste e i migliori contributori del mese."],
"ES": ["<strong>🎄 ¡Felices fiestas de parte de todo el equipo de Michelin Truckfly!</strong>",
       "Gracias por recorrer 2026 con nosotros. Cada opinión, cada foto y cada aviso que compartes ayuda a miles de compañeros en la carretera.",
       "Pases las fiestas al volante o en familia, te deseamos buenos momentos, un merecido descanso y <strong>¡un excelente 2027!</strong>",
       "Y antes de desconectar, descubre cómo ayudar a tus paradas favoritas a ganar el Michelin Truckfly Awards, nuestro truco para localizar las paradas cerradas en las fiestas y a los mejores colaboradores del mes."],
"EN": ["<strong>🎄 Happy holidays from the whole Michelin Truckfly team!</strong>",
       "Thank you for being on the road with us in 2026. Every review, photo and alert you share helps thousands of fellow drivers.",
       "Whether you spend the holidays behind the wheel or with your family, we wish you great moments, a well-earned rest and <strong>a fantastic 2027!</strong>",
       "And before you switch off, find out how to help your favourite stops win a Michelin Truckfly Award, our tip to spot closed stops over the holidays and this month’s top contributors."],
"NL": ["<strong>🎄 Fijne feestdagen van het hele Michelin Truckfly team!</strong>",
       "Bedankt dat je in 2026 met ons onderweg was. Elke review, elke foto en elke melding die je deelt, helpt duizenden collega’s op de weg.",
       "Of je de feestdagen nu achter het stuur of met je familie doorbrengt: we wensen je mooie momenten, verdiende rust en <strong>een top 2027!</strong>",
       "En voor je even uitschakelt: ontdek hoe je je favoriete stops helpt een Michelin Truckfly Award te winnen, onze tip om gesloten stops tijdens de feestdagen te zien en de topbijdragers van de maand."],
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

# ---------- 2. L'astuce du mois : marqueur transparent = fermeture temporaire (ex-section code promo, fond blanc) ----------
TIP = {
"FR": ("2. L’astuce du mois" + NB + ": repère les arrêts fermés pendant les fêtes",
       ["Pendant les fêtes, beaucoup d’établissements ferment quelques jours.",
        "Sur la carte Michelin Truckfly, quand un établissement a déclaré sa fermeture, <strong>son marqueur devient transparent</strong>. Et sur sa fiche, <strong>un message en rouge</strong> t’indique qu’il est fermé.",
        "<strong>Avant de partir, jette un œil au marqueur" + NB + ":</strong> tu évites un détour pour trouver porte close.",
        "Tu tombes sur un lieu fermé qui n’est pas signalé" + NB + "? Laisse un avis pour prévenir les collègues."],
       "J’ouvre l’appli"),
"IT": ("2. Il consiglio del mese: individua le soste chiuse durante le feste",
       ["Durante le feste, molte strutture chiudono qualche giorno.",
        "Sulla mappa di Michelin Truckfly, quando una struttura ha dichiarato la chiusura, <strong>il suo indicatore diventa trasparente</strong>. E sulla sua scheda, <strong>un messaggio in rosso</strong> ti indica che è chiusa.",
        "<strong>Prima di partire, dai un’occhiata all’indicatore:</strong> eviti una deviazione per trovare la porta chiusa.",
        "Trovi un posto chiuso che non è segnalato? Lascia una recensione per avvisare i colleghi."],
       "Apro l’app"),
"ES": ("2. El truco del mes: localiza las paradas cerradas en las fiestas",
       ["En las fiestas, muchos establecimientos cierran unos días.",
        "En el mapa de Michelin Truckfly, cuando un establecimiento ha declarado su cierre, <strong>su marcador se vuelve transparente</strong>. Y en su ficha, <strong>un mensaje en rojo</strong> te indica que está cerrado.",
        "<strong>Antes de salir, echa un vistazo al marcador:</strong> te ahorras un desvío para encontrarte la puerta cerrada.",
        "¿Te encuentras un sitio cerrado que no está indicado? Deja una opinión para avisar a los compañeros."],
       "Abro la app"),
"EN": ("2. Tip of the month: spot closed stops over the holidays",
       ["Over the holidays, many places close for a few days.",
        "On the Michelin Truckfly map, when a place has declared a closure, <strong>its marker turns transparent</strong>. And on its page, <strong>a red message</strong> tells you it’s closed.",
        "<strong>Before you set off, check the marker:</strong> you avoid a detour only to find the door shut.",
        "Come across a closed place that isn’t flagged? Leave a review to warn other drivers."],
       "Open the app"),
"NL": ("2. Tip van de maand: zie welke stops dicht zijn tijdens de feestdagen",
       ["Tijdens de feestdagen sluiten veel locaties een paar dagen.",
        "Op de kaart van Michelin Truckfly wordt <strong>de marker van een locatie transparant</strong> als die een sluiting heeft doorgegeven. En op de pagina van de locatie zie je <strong>een rood bericht</strong> dat ze dicht is.",
        "<strong>Kijk voor vertrek even naar de marker:</strong> zo rij je niet om voor een gesloten deur.",
        "Kom je een gesloten plek tegen die niet gemeld is? Laat een review achter om collega’s te waarschuwen."],
       "Ik open de app"),
}
for r in R[17:22]:
    t, paras, label = TIP[lang(r)]; s2 = items(r)
    s2[0]["content"] = f'<h2 class="default-heading2"><span style="vertical-align:baseline;font-size:32px;color:rgb(0, 0, 0);">{t}</span></h2>'
    s2[1]["content"] = '<p class="default"><br></p>' + BR.join(P(x) for x in paras) + BR
    btn(s2[3], label, APP)
    del s2[2]  # capture code promo de novembre retirée (à remplacer par une capture du marqueur si dispo)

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

# ---------- Image des fêtes (Louna la remplace) : juste sous le header, pour toutes les langues ----------
fete = copy.deepcopy(R[7]); fete.pop("condition", None); fete["title"] = "Image fêtes"
for x in walk(fete):
    if "id" in x: x["id"] = str(uuid.uuid4())
img = items(fete)[0]
img["content"] = {"href": APP, "src": "https://creative-assets.mailinblue.com/react-editor/placeholder-images/defaultproduct.png"}
R.insert(2, fete)

out = yaml.safe_dump(src, allow_unicode=True, sort_keys=False, width=10**9)
ids = re.findall(r"^\s*id: (\S+)", out, re.M); assert len(ids) == len(set(ids))
assert "MICHELIN" not in out and "Black Friday" not in out.split("subject")[1][:400]
(D / "template_final.txt").write_text(out)
print("ok", len(R), "rows")

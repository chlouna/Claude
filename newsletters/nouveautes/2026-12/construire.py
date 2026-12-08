"""Nouveautés Trucker 21/12/2026 : rétrospective 2026 + nouveauté du mois (visionneuse photo) + teasing mirroring.
Base : code Nouveautés de novembre (2026-11/template_final_v9.txt). 5 langues, tu / je."""
import copy, re, uuid, yaml
from pathlib import Path
D = Path(__file__).parent
d = yaml.safe_load(open(D.parent / "2026-11" / "template_final_v9.txt"))
R = d["body"]["content"][0]["content"]
L = ["FR", "IT", "ES", "EN", "NL"]
NB = "&nbsp;"
BLK = 'style="color: rgb(0, 0, 0);"'
BR = "<p><br></p>"
PLACEHOLDER = "https://creative-assets.mailinblue.com/react-editor/placeholder-images/defaultproduct.png"
APP = "https://truckflyapp.onelink.me/2ysq/r4vkfd60"
def P(t, st=BLK): return f"<p><span {st}>{t}</span></p>"
def UL(items): return "<ul>" + "".join(f'<li {BLK}>{t}</li>' for t in items) + "</ul>"
def H3(t, color="rgb(6, 24, 102)"): return f'<h3 class="default-heading3"><span style="font-style:normal;text-decoration:none;font-weight:700;color:{color};">{t}</span></h3>'
def btn(b, label):
    h = f'<p><span style="color: rgb(0, 0, 0);"><strong>{label}</strong></span></p>'
    b["text"] = h; b["content"]["text"] = h; b["content"]["href"] = APP
def newids(o):
    if isinstance(o, dict):
        if "id" in o: o["id"] = str(uuid.uuid4())
        for v in o.values(): newids(v)
    elif isinstance(o, list): [newids(v) for v in o]
def items(r): return r["content"][0]["content"]

T = {
"FR": dict(
 subject="🎄 Ton année 2026 sur Michelin Truckfly",
 banner=("Les nouveautés de", "ton année 2026" + NB + "!"),
 h2=("Avant les fêtes, on fait le ", "bilan de l’année", NB + ":"),
 intro=["2026 se termine, et ton appli Michelin Truckfly a bien changé cette année.",
        "Avant les fêtes, on te propose un petit tour des nouveautés qui ont marqué l’année. Et à la fin, un avant-goût de ce qui t’attend en 2027 👀",
        "Pour profiter de tout, pense juste à <strong>mettre ton appli à jour</strong>."],
 s1=("Nouveau ce mois-ci" + NB + ": vois les photos en grand",
     ["Appuie sur la <strong>photo de profil</strong> d’un conducteur ou sur la <strong>photo de son camion</strong>" + NB + ": elle s’affiche en grand.",
      "<strong>Pratique</strong> pour reconnaître un collègue croisé sur une aire, ou admirer un beau camion" + NB + "!"],
     "Je mets à jour mon appli"),
 s2=("Ta communauté sur la route", "Cette année, Michelin Truckfly est devenu un vrai réseau entre chauffeurs" + NB + ":",
     ["<strong>Ton Profil Trucker</strong>" + NB + ": ton profil perso, tes avis sur les établissements et tes arrêts préférés.",
      "<strong>Tes amis sur l’appli</strong>" + NB + ": ajoute des amis en un appui, vois où ils s’arrêtent et profite de leurs recommandations.",
      "<strong>Le fil de la communauté</strong>" + NB + ": retrouve en un coup d’œil l’activité des autres conducteurs, leurs photos, commentaires et recommandations.",
      "<strong>Les amis en commun</strong>" + NB + ": retrouve les chauffeurs que tu connais et agrandis ton réseau.",
      "<strong>Les likes</strong>" + NB + ": like les photos, commentaires et recommandations des autres, directement depuis le fil.",
      "<strong>La langue de ton choix</strong>" + NB + ": change la langue directement dans l’appli (Paramètres &gt; Langue de l’application), sans toucher aux réglages du téléphone."]),
 gps="Ton GPS Premium en 2026",
 s3=("6 nouveautés pour rouler plus serein",
     ["<strong>Le multi-étapes</strong>" + NB + ": ajoute plusieurs étapes à un même itinéraire.",
      "<strong>L’alerte péage</strong>" + NB + ": tu es prévenu à l’approche d’un péage, pour te placer sur la bonne voie et préparer ton badge.",
      "<strong>Street View à l’arrivée</strong>" + NB + ": vois ta destination avant d’y arriver.",
      "<strong>Le nom de la voie</strong> toujours affiché en bas de l’écran.",
      "<strong>Le mode preview</strong>" + NB + ": affiche ou masque les établissements autour de ton itinéraire, pour une carte plus lisible et une route mieux visible.",
      "<strong>Les alertes au choix</strong>" + NB + ": garde seulement celles qui te sont utiles."]),
 mir=("Ce qui t’attend en 2027 👀",
      ["On prépare une <strong>grande nouveauté</strong> pour l’année prochaine" + NB + ": <strong>le mirroring</strong>.",
       "Elle n’est pas encore disponible, mais on t’en dit plus très vite. Reste connecté" + NB + "!"]),
 fin=["Merci d’avoir roulé avec nous en 2026. Toute l’équipe Michelin Truckfly te souhaite de très belles fêtes et <strong>une excellente année 2027" + NB + "!</strong> 🎄"]),
"IT": dict(
 subject="🎄 Il tuo 2026 su Michelin Truckfly",
 banner=("Le novità", "del tuo 2026!"),
 h2=("Prima delle feste, facciamo il ", "bilancio dell’anno", ":"),
 intro=["Il 2026 sta finendo e la tua app Michelin Truckfly è cambiata parecchio quest’anno.",
        "Prima delle feste, ti proponiamo un piccolo giro tra le novità che hanno segnato l’anno. E alla fine, un’anticipazione di quello che ti aspetta nel 2027 👀",
        "Per approfittarne, ricordati solo di <strong>aggiornare la tua app</strong>."],
 s1=("Nuovo questo mese: guarda le foto in grande",
     ["Tocca la <strong>foto profilo</strong> di un autista o la <strong>foto del suo camion</strong>: si apre in grande.",
      "<strong>Comodo</strong> per riconoscere un collega incontrato in un’area di sosta, o ammirare un bel camion!"],
     "Aggiorno la mia app"),
 s2=("La tua community sulla strada", "Quest’anno Michelin Truckfly è diventata una vera rete tra autisti:",
     ["<strong>Il tuo Profilo Trucker</strong>: il tuo profilo personale, le tue recensioni sulle strutture e le tue soste preferite.",
      "<strong>I tuoi amici nell’app</strong>: aggiungi amici con un tocco, vedi dove si fermano e approfitta dei loro consigli.",
      "<strong>Il feed della community</strong>: vedi a colpo d’occhio l’attività degli altri autisti, le loro foto, i commenti e i consigli.",
      "<strong>Gli amici in comune</strong>: ritrova gli autisti che conosci e allarga la tua rete.",
      "<strong>I like</strong>: metti like a foto, commenti e consigli degli altri, direttamente dal feed.",
      "<strong>La lingua che vuoi</strong>: cambia la lingua direttamente nell’app (Impostazioni &gt; Lingua dell’app), senza toccare le impostazioni del telefono."]),
 gps="Il tuo GPS Premium nel 2026",
 s3=("6 novità per viaggiare più sereno",
     ["<strong>Il multi-tappa</strong>: aggiungi più tappe allo stesso itinerario.",
      "<strong>L’avviso casello</strong>: vieni avvisato quando ti avvicini a un casello, per metterti sulla corsia giusta e preparare il telepedaggio.",
      "<strong>Street View all’arrivo</strong>: vedi la tua destinazione prima di arrivarci.",
      "<strong>Il nome della strada</strong> sempre visibile in basso sullo schermo.",
      "<strong>La modalità preview</strong>: mostra o nascondi le strutture intorno al tuo itinerario, per una mappa più leggibile e un percorso più visibile.",
      "<strong>Gli avvisi a scelta</strong>: tieni solo quelli che ti sono utili."]),
 mir=("Ecco cosa ti aspetta nel 2027 👀",
      ["Stiamo preparando una <strong>grande novità</strong> per il prossimo anno: <strong>il mirroring</strong>.",
       "Non è ancora disponibile, ma ti diremo di più molto presto. Resta connesso!"]),
 fin=["Grazie per aver viaggiato con noi nel 2026. Tutto il team Michelin Truckfly ti augura buone feste e <strong>un ottimo 2027!</strong> 🎄"]),
"ES": dict(
 subject="🎄 Tu 2026 en Michelin Truckfly",
 banner=("¡Las novedades", "de tu 2026!"),
 h2=("Antes de las fiestas, hacemos ", "balance del año", ":"),
 intro=["2026 se acaba, y tu app Michelin Truckfly ha cambiado mucho este año.",
        "Antes de las fiestas, te proponemos un pequeño repaso de las novedades que han marcado el año. Y al final, un adelanto de lo que te espera en 2027 👀",
        "Para disfrutarlo todo, solo tienes que <strong>actualizar tu app</strong>."],
 s1=("Nuevo este mes: mira las fotos en grande",
     ["Toca la <strong>foto de perfil</strong> de un conductor o la <strong>foto de su camión</strong>: se abre en grande.",
      "<strong>Práctico</strong> para reconocer a un compañero que te cruzaste en un área de servicio, ¡o admirar un buen camión!"],
     "Actualizo mi app"),
 s2=("Tu comunidad en la carretera", "Este año, Michelin Truckfly se ha convertido en una verdadera red entre conductores:",
     ["<strong>Tu Perfil Trucker</strong>: tu perfil personal, tus opiniones sobre los establecimientos y tus paradas favoritas.",
      "<strong>Tus amigos en la app</strong>: añade amigos con un toque, mira dónde paran y aprovecha sus recomendaciones.",
      "<strong>El feed de la comunidad</strong>: ve de un vistazo la actividad de los demás conductores, sus fotos, comentarios y recomendaciones.",
      "<strong>Los amigos en común</strong>: encuentra a los conductores que conoces y amplía tu red.",
      "<strong>Los likes</strong>: da like a las fotos, comentarios y recomendaciones de los demás, directamente desde el feed.",
      "<strong>El idioma que quieras</strong>: cambia el idioma directamente en la app (Ajustes &gt; Idioma de la aplicación), sin tocar la configuración del teléfono."]),
 gps="Tu GPS Premium en 2026",
 s3=("6 novedades para conducir más tranquilo",
     ["<strong>El multietapa</strong>: añade varias etapas a un mismo itinerario.",
      "<strong>La alerta de peaje</strong>: te avisa cuando te acercas a un peaje, para colocarte en el carril correcto y preparar tu telepeaje.",
      "<strong>Street View a la llegada</strong>: mira tu destino antes de llegar.",
      "<strong>El nombre de la vía</strong> siempre visible en la parte inferior de la pantalla.",
      "<strong>El modo preview</strong>: muestra u oculta los establecimientos alrededor de tu itinerario, para un mapa más claro y una ruta más visible.",
      "<strong>Las alertas a tu elección</strong>: quédate solo con las que te sirven."]),
 mir=("Lo que te espera en 2027 👀",
      ["Estamos preparando una <strong>gran novedad</strong> para el año que viene: <strong>el mirroring</strong>.",
       "Todavía no está disponible, pero muy pronto te contamos más. ¡No te desconectes!"]),
 fin=["Gracias por recorrer 2026 con nosotros. Todo el equipo de Michelin Truckfly te desea felices fiestas y <strong>¡un excelente 2027!</strong> 🎄"]),
"EN": dict(
 subject="🎄 Your 2026 on Michelin Truckfly",
 banner=("Your year 2026", "in new features!"),
 h2=("Before the holidays, let’s look back at ", "your year", ":"),
 intro=["2026 is coming to an end, and your Michelin Truckfly app has changed a lot this year.",
        "Before the holidays, here’s a quick tour of the new features that made the year. And at the end, a sneak peek at what’s coming in 2027 👀",
        "To enjoy them all, just <strong>update your app</strong>."],
 s1=("New this month: see photos full size",
     ["Tap a driver’s <strong>profile photo</strong> or the <strong>photo of their truck</strong>: it opens full size.",
      "<strong>Handy</strong> for recognising a colleague you met at a truck stop, or admiring a great truck!"],
     "Update my app"),
 s2=("Your community on the road", "This year, Michelin Truckfly became a real network between drivers:",
     ["<strong>Your Trucker Profile</strong>: your own profile, your reviews of places and your favourite stops.",
      "<strong>Your friends in the app</strong>: add friends in one tap, see where they stop and benefit from their recommendations.",
      "<strong>The community feed</strong>: see other drivers’ activity at a glance, with their photos, comments and recommendations.",
      "<strong>Mutual friends</strong>: find drivers you know and grow your network.",
      "<strong>Likes</strong>: like other drivers’ photos, comments and recommendations, straight from the feed.",
      "<strong>The language of your choice</strong>: change the language right in the app (Settings &gt; App language), without touching your phone settings."]),
 gps="Your GPS Premium in 2026",
 s3=("6 new features to drive with peace of mind",
     ["<strong>Multi-stop routes</strong>: add several stops to the same route.",
      "<strong>The toll alert</strong>: you’re warned as you approach a toll, so you can get in the right lane and have your toll tag ready.",
      "<strong>Street View on arrival</strong>: see your destination before you get there.",
      "<strong>The road name</strong> always shown at the bottom of the screen.",
      "<strong>Preview mode</strong>: show or hide the places around your route, for a clearer map and a better view of the road.",
      "<strong>Alerts your way</strong>: keep only the ones that are useful to you."]),
 mir=("What’s coming in 2027 👀",
      ["We’re preparing a <strong>big new feature</strong> for next year: <strong>mirroring</strong>.",
       "It’s not available yet, but we’ll tell you more very soon. Stay tuned!"]),
 fin=["Thank you for being on the road with us in 2026. The whole Michelin Truckfly team wishes you happy holidays and <strong>a fantastic 2027!</strong> 🎄"]),
"NL": dict(
 subject="🎄 Jouw 2026 op Michelin Truckfly",
 banner=("Jouw 2026", "in nieuwe functies!"),
 h2=("Voor de feestdagen blikken we terug op ", "het jaar", ":"),
 intro=["2026 loopt ten einde en je Michelin Truckfly app is dit jaar flink veranderd.",
        "Voor de feestdagen nemen we je mee langs de nieuwe functies die het jaar hebben getekend. En aan het eind een voorproefje van wat je in 2027 te wachten staat 👀",
        "Om overal van te genieten, hoef je alleen <strong>je app bij te werken</strong>."],
 s1=("Nieuw deze maand: bekijk foto’s in het groot",
     ["Tik op de <strong>profielfoto</strong> van een chauffeur of op de <strong>foto van zijn truck</strong>: die opent in het groot.",
      "<strong>Handig</strong> om een collega te herkennen die je op een parking tegenkwam, of om een mooie truck te bewonderen!"],
     "Ik werk mijn app bij"),
 s2=("Jouw community onderweg", "Dit jaar werd Michelin Truckfly een echt netwerk tussen chauffeurs:",
     ["<strong>Je Truckerprofiel</strong>: je eigen profiel, je reviews van locaties en je favoriete stops.",
      "<strong>Je vrienden in de app</strong>: voeg vrienden toe met één tik, zie waar ze stoppen en profiteer van hun aanbevelingen.",
      "<strong>De communityfeed</strong>: zie in één oogopslag de activiteit van andere chauffeurs, met hun foto’s, reacties en aanbevelingen.",
      "<strong>Gemeenschappelijke vrienden</strong>: vind chauffeurs die je kent en breid je netwerk uit.",
      "<strong>Likes</strong>: like foto’s, reacties en aanbevelingen van anderen, rechtstreeks vanuit de feed.",
      "<strong>De taal die jij wilt</strong>: wijzig de taal direct in de app (Instellingen &gt; Taal van de app), zonder je telefooninstellingen aan te passen."]),
 gps="Jouw GPS Premium in 2026",
 s3=("6 nieuwe functies om relaxter te rijden",
     ["<strong>Meerdere tussenstops</strong>: voeg meerdere stops toe aan dezelfde route.",
      "<strong>De tolwaarschuwing</strong>: je krijgt een melding als je een tolpoort nadert, zodat je op tijd de juiste rijstrook kiest en je tolbadge klaar hebt.",
      "<strong>Street View bij aankomst</strong>: zie je bestemming voordat je er bent.",
      "<strong>De straatnaam</strong> altijd onderaan in beeld.",
      "<strong>De previewmodus</strong>: toon of verberg de locaties rond je route, voor een overzichtelijkere kaart en een beter zicht op de weg.",
      "<strong>Meldingen naar keuze</strong>: houd alleen de meldingen die je nuttig vindt."]),
 mir=("Wat je in 2027 te wachten staat 👀",
      ["We werken aan een <strong>grote nieuwe functie</strong> voor volgend jaar: <strong>mirroring</strong>.",
       "Die is nog niet beschikbaar, maar we vertellen je er snel meer over. Blijf op de hoogte!"]),
 fin=["Bedankt dat je in 2026 met ons onderweg was. Het hele Michelin Truckfly team wenst je fijne feestdagen en <strong>een top 2027!</strong> 🎄"]),
}

def lang(r):
    c = r.get("condition", "")
    if '"EN"' in c: return "EN"
    for l in ("FR", "IT", "ES", "NL"):
        if f'"{l}"' in c: return l

# Objet
d["subject"] = ("{% if \"FR\" in contact.LANG %}" + T["FR"]["subject"] + "{% elif \"IT\" in contact.LANG %}" + T["IT"]["subject"]
    + "{% elif \"ES\" in contact.LANG %}" + T["ES"]["subject"] + "{% elif \"NL\" in contact.LANG %}" + T["NL"]["subject"]
    + "{% else %}" + T["EN"]["subject"] + "{% endif %}")

# Bannière (h1 sur 2 lignes)
for r in R[2:7]:
    H1 = '<h1 class="default-heading1" style="font-family:arial, helvetica, sans-serif;font-size:36px;margin:0px;text-align:left;word-break:break-word;"><span style="font-family: Arial, Helvetica, sans-serif; font-size: 32px; color: rgb(13, 13, 13);">{}</span></h1>'
    items(r)[0]["content"] = "".join(H1.format(x) for x in T[lang(r)]["banner"])
# Sous-titre
for r in R[7:12]:
    pre, hl, post = T[lang(r)]["h2"]
    items(r)[0]["content"] = (f'<h2 class="default-heading2"><span style="color: rgb(6, 24, 102);">{pre}<span style="color: rgb(6, 24, 102); background-color: rgb(255, 255, 26);">{hl}</span>{post}</span></h2>')
# Intro
for r in R[12:17]:
    items(r)[0]["content"] = BR.join(P(x) for x in T[lang(r)]["intro"])

# Section communauté = copie des lignes amis en commun (image amis conservée)
comm = copy.deepcopy(R[17:22])
for r in comm:
    t = T[lang(r)]["s2"]; it = items(r)
    it[0]["content"] = H3(t[0]); it[1]["content"] = P(t[1]) + UL(t[2])
    r["title"] = f"Communauté {lang(r)}"
    newids(r)
# Section 1 : visionneuse photo (lignes amis en commun réutilisées, image à remplacer)
for r in R[17:22]:
    t = T[lang(r)]["s1"]; it = items(r)
    it[0]["content"] = H3(t[0]); it[1]["content"] = BR.join(P(x) for x in t[1])
    it[2]["content"] = {"href": APP, "src": PLACEHOLDER}
    btn(it[3], t[2]); r["title"] = f"Photos en grand {lang(r)}"
# Bandeau GPS
for r in R[22:27]:
    items(r)[1]["content"] = f'<p><strong>{T[lang(r)]["gps"]}</strong></p>'
# Liste GPS
for r in R[27:32]:
    t = T[lang(r)]["s3"]; it = items(r)
    it[0]["content"] = H3(t[0]); it[1]["content"] = UL(t[1]); r["title"] = f"GPS 2026 {lang(r)}"
# Teasing mirroring (fond bleu nuit, titre jaune, texte blanc, sans bouton)
mir = copy.deepcopy(R[27:32])
WH = 'style="color: rgb(255, 255, 255);"'
for r in mir:
    t = T[lang(r)]["mir"]; it = items(r)
    r["layout"]["default"]["background-color"] = "#061866"
    r["layout"]["default"]["padding-top"] = "20px"; r["layout"]["default"]["padding-bottom"] = "20px"
    it[0]["content"] = H3(t[0], "rgb(255, 255, 26)"); it[1]["content"] = BR.join(P(x, WH) for x in t[1])
    del it[2]; r["title"] = f"Mirroring {lang(r)}"; newids(r)
# Clôture
fin = copy.deepcopy(R[12:17])
for r in fin:
    items(r)[0]["content"] = BR.join(P(x) for x in T[lang(r)]["fin"]); r["title"] = f"Vœux {lang(r)}"; newids(r)


# Captures GPS (Street View + nom de la voie de novembre), 2 colonnes, avant la liste GPS
caps = []
for k in range(5):
    sv, rue = copy.deepcopy(R[32 + k]), R[37 + k]
    col1 = sv["content"][0]
    img1 = [i for i in col1["content"] if i["type"] == "image"][0]
    img2 = copy.deepcopy([i for i in rue["content"][0]["content"] if i["type"] == "image"][0])
    for im in (img1, img2):
        im["content"]["href"] = APP
        im["layout"]["default"]["width"] = "70%"; im["layout"]["default"].pop("canvas-height", None)
    col1["content"] = [img1]
    col2 = copy.deepcopy(col1); col2["content"] = [img2]
    sv["content"] = [col1, col2]; sv["dist"] = "6-6"; sv["title"] = f"Captures GPS {lang(sv)}"
    newids(sv); caps.append(sv)

NEW = R[:22] + comm + R[22:27] + caps + R[27:32] + mir + fin + R[47:]
d["body"]["content"][0]["content"] = NEW
out = yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10**9)
ids = re.findall(r"^\s*id: (\S+)", out, re.M); assert len(ids) == len(set(ids))
assert "MICHELIN" not in out and "wew" not in out
for k in ["Street View", "Agrandis ton réseau", "Les alertes de la communauté, à ta façon"]:
    assert k not in out or k == "Street View", k
(D / "template_final.txt").write_text(out)
print("ok", len(NEW), "rows")
for r in NEW: print(r.get("title"), "|", lang(r) or "")

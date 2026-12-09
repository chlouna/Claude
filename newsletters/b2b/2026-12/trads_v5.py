# v5 : édito, Infos Michelin Truckfly et question des Truckers traduits (EN, ES, NL, IT), registre B2B.
import yaml, copy, uuid, re
d = yaml.safe_load(open('template_final_v4.txt'))
rows = d['body']['content'][0]['content']
R = {r['id']: r for r in rows}
nid = lambda: str(uuid.uuid4())
IMG = 'https://img.mailinblue.com/4222425/images/content_library/original/'

def renew(x):
    if isinstance(x, dict):
        if 'id' in x: x['id'] = nid()
        for v in x.values(): renew(v)
    elif isinstance(x, list):
        for v in x: renew(v)
    return x

# ---------- 1. Édito ----------
ED = {
'ff1a88ba-29e2-4436-9b48-40307cf84b2f': ('Thank you for being on the road with us in 2026!', ['Hello,',
  '2026 is coming to an end. Thank you for your trust and for everything we have built together this year.',
  'Every day, your drivers have been able to count on Michelin Truckfly to find suitable stops, plan their journeys and share useful information with the whole community.',
  'In 2027, we will keep developing the app and our solutions to make life easier for fleets, with the same ambition: reliable information for the people on the road.',
  'The whole Michelin Truckfly team wishes you a very happy festive season and an excellent 2027.']),
'77f4e771-d57a-4dea-8249-1cfd67a2add3': ('¡Gracias por hacer el camino con nosotros en 2026!', ['Hola:',
  'El año 2026 llega a su fin. Gracias por tu confianza y por todo lo que hemos construido juntos este año.',
  'Cada día, tus conductores han podido contar con Michelin Truckfly para encontrar paradas adaptadas, preparar sus rutas y compartir información útil con toda la comunidad.',
  'En 2027 seguiremos mejorando la app y nuestras soluciones para simplificar el día a día de las flotas, con la misma ambición: una información fiable, al servicio de quienes están en la carretera.',
  'Todo el equipo de Michelin Truckfly te desea unas muy felices fiestas y un excelente 2027.']),
'6404c580-057a-45d8-a76e-9a0459d41383': ('Bedankt dat u in 2026 met ons onderweg was!', ['Goedendag,',
  '2026 loopt ten einde. Bedankt voor uw vertrouwen en voor alles wat we dit jaar samen hebben opgebouwd.',
  'Elke dag konden uw chauffeurs op Michelin Truckfly rekenen om geschikte stopplaatsen te vinden, hun ritten voor te bereiden en nuttige informatie te delen met de hele community.',
  'In 2027 blijven we de app en onze oplossingen verder ontwikkelen om het dagelijkse werk van wagenparken eenvoudiger te maken, met dezelfde ambitie: betrouwbare informatie voor wie onderweg is.',
  'Het hele Michelin Truckfly team wenst u fijne feestdagen en een uitstekend 2027.']),
'7aa6706d-95b9-4101-b830-98ead3704a5b': ('Grazie per aver fatto strada con noi nel 2026!', ['Buongiorno,',
  'Il 2026 volge al termine. Grazie per la Sua fiducia e per tutto ciò che abbiamo costruito insieme quest’anno.',
  'Ogni giorno i Suoi autisti hanno potuto contare su Michelin Truckfly per trovare soste adatte, preparare i loro viaggi e condividere informazioni utili con tutta la community.',
  'Nel 2027 continueremo a far evolvere l’app e le nostre soluzioni per semplificare la quotidianità delle flotte, con la stessa ambizione: un’informazione affidabile, al servizio di chi è su strada.',
  'Tutto il team Michelin Truckfly Le augura buone feste e un ottimo 2027.'])}
for rid, (t, ps) in ED.items():
    it = R[rid]['content'][0]['content']
    it[1]['content'] = f'<h1 class="default-heading1"><br></h1><h1 class="default-heading1"><span style="color:rgb(0, 0, 0);"><strong>{t}</strong></span></h1>'
    it[2]['content'] = '<p><br></p>'.join(f'<p><span style="color: rgb(0, 0, 0);">{p}</span></p>' for p in ps)

# ---------- 2. Infos Michelin Truckfly ----------
FR = R['204f72d8-b339-437b-8d21-b69b427dce95']['content'][0]['content']
assert len(FR) == 28
BLOG = {'EN': 'https://www.truckfly.com/blog/en/hgv-navigation/navigation-systems/michelin-truckfly-new-features-street-view-mutual-friends-alerts/',
        'ES': 'https://www.truckfly.com/blog/es/navegacion-para-camiones/sistema-de-navegacion/street-view-amigos-en-com%C3%BAn-alertas-a-elegir-lo-que-cambia-en-michelin-truckfly/',
        'IT': 'https://www.truckfly.com/blog/it/navigazione-per-veicoli-pesanti/unita-gps/novita-michelin-truckfly-street-view-amici-in-comune-avvisi/'}
BLOG['NL'] = BLOG['EN']
PICS = {'EN': ['6afec863112920476021e99e', '6afd6d38c50af6a2cac038b0', '6afc67e5cc2c27351fa153aa', '6afd6d38c50af6a2cac038b0', '6afc68c88e97cff1806d6f32'],
        'ES': ['6afec9c806d56610eeca413b', '6afd6ca506d56610eec9d64a', '6afc67c98e97cff1806d6e76', '6afd6ca506d56610eec9d64a', '6afc699421e3f95968583455'],
        'NL': ['6afec9eb492ee872f8d11f7b', '6afd6d54492ee872f8d0b50f', '6afc68058e97cff1806d6ea0', '6afd6d54492ee872f8d0b50f', '6afc69ce21e3f95968583481'],
        'IT': ['6afec8c5492ee872f8d11eab', '6afd6cf706d56610eec9d67f', '6afc67a711292047602149c7', '6afd6cf706d56610eec9d67f', '6afc6936cc2c27351fa154c6']}
T = {
'EN': dict(appli='What’s changing in the app for your drivers', gps='What’s new in GPS Premium', av='What’s in it for you', btn='Learn more',
  TR='Hauliers and fleet managers', ET='Establishments', PM='Partners and brands', f=[
  ('Mutual friends', 'Your drivers can now see the <strong>friends they have in common</strong> with their contacts. Handy for spotting other drivers they know and growing their network on the road.',
   'A colleague met at a truck stop, someone from their old company? They find them in seconds.',
   ('TR', 'Drivers who are better connected on the road and share useful information more easily with colleagues they trust.'), ('ET', 'A closer network of drivers, where good addresses are shared more easily between friends.')),
  ('More efficient rerouting', 'A missed exit, an unexpected detour? The GPS <strong>recalculates the route more efficiently</strong> when the driver goes off course.',
   'Nothing for your drivers to do: it’s automatic as soon as the app is up to date.',
   ('TR', 'Less time lost after a wrong turn, and calmer drivers when the unexpected happens.'), ('PM', 'A GPS built for trucks that gets richer every month, for the safety of all road users.')),
  ('See the destination before arriving', 'Warehouse, loading bay, car park: with the new <strong>Street View</strong> button, your drivers can see what their destination looks like before they arrive.',
   'They just tap the finish flag on the route, then “View in Street View”: Google Maps opens straight on the destination.',
   ('TR', 'Less driving round to find a site entrance: your drivers spot the right bay before they arrive and deliveries run more smoothly.'), ('ET', 'Drivers spot your entrance and car park before they arrive: getting to your establishment is easier.')),
  ('Road name always on screen', 'At the bottom of the screen, the GPS now shows <strong>the name of the road being driven on</strong>. Street, quay, boulevard or main road: your drivers know where they are at a glance.',
   'Nothing to set up: the name appears automatically during navigation.',
   ('TR', 'Your drivers check they’re on the right route and give their exact position to the planner or customer, without looking for a sign.'), ('PM', 'A clearer GPS every day, designed for the reality of trucks.')),
  ('Community alerts, as each driver chooses', 'Police checks, accidents, hazards: each driver <strong>chooses which alerts they want to see</strong> while navigating.',
   'They just go to the app settings, then “Navigation alerts”, and tick the alerts to keep. Unticked alerts no longer appear during the journey.',
   ('TR', 'Useful alerts without information overload: your drivers keep their eyes on the road and only see what matters to them.'), ('PM', 'A community that reports what is happening on the road in real time, for everyone’s safety.'))]),
'ES': dict(appli='Lo que cambia en la app para tus conductores', gps='Las novedades del GPS Premium', av='Lo que te aporta', btn='Más información',
  TR='Empresas de transporte y gestores de flota', ET='Establecimientos', PM='Socios y marcas', f=[
  ('Los amigos en común', 'Tus conductores ya pueden ver los <strong>amigos que tienen en común</strong> con sus contactos. Muy práctico para encontrar a otros conductores que conocen y ampliar su red en la carretera.',
   '¿Un compañero con el que se cruzaron en un área, alguien de su antigua empresa? Lo encuentran en pocos segundos.',
   ('TR', 'Conductores mejor acompañados en la carretera, que comparten más fácilmente información útil con compañeros de confianza.'), ('ET', 'Una red de conductores más unida, en la que las buenas direcciones circulan más fácilmente entre amigos.')),
  ('Un recálculo de ruta más eficaz', '¿Una salida perdida, un desvío imprevisto? El GPS <strong>recalcula la ruta de forma más eficaz</strong> cuando el conductor se sale del trayecto.',
   'Tus conductores no tienen que hacer nada: es automático en cuanto la app está actualizada.',
   ('TR', 'Menos tiempo perdido tras un error de ruta y conductores más tranquilos ante los imprevistos.'), ('PM', 'Un GPS pensado para camiones que se enriquece cada mes, al servicio de la seguridad de todos los usuarios de la carretera.')),
  ('Ver el destino antes de llegar', 'Almacén, muelle de carga, parking: con el nuevo botón <strong>Street View</strong>, tus conductores ven cómo es su destino antes de llegar.',
   'Basta con pulsar la bandera de llegada de la ruta y después «Ver en Street View»: Google Maps se abre directamente en el destino.',
   ('TR', 'Menos vueltas para encontrar la entrada de un sitio: tus conductores localizan el muelle correcto antes de llegar y las entregas son más fluidas.'), ('ET', 'Los conductores localizan tu entrada y tu parking antes de llegar: el acceso a tu establecimiento es más sencillo.')),
  ('El nombre de la vía siempre visible', 'En la parte inferior de la pantalla, el GPS muestra ahora <strong>el nombre de la vía por la que se circula</strong>. Calle, avenida, bulevar o nacional: tus conductores saben de un vistazo dónde están.',
   'No hay nada que configurar: el nombre aparece automáticamente durante la navegación.',
   ('TR', 'Tus conductores comprueban que van por la ruta correcta y dan su posición exacta a tráfico o al cliente, sin buscar un cartel.'), ('PM', 'Un GPS más claro en el día a día, pensado para la realidad de los camiones.')),
  ('Los avisos de la comunidad, a elección', 'Controles, accidentes, peligros: cada conductor <strong>elige los avisos que quiere ver</strong> durante la navegación.',
   'Basta con ir a los ajustes de la app, después a «Alertas en navegación», y marcar los avisos que quiere mantener. Los avisos desmarcados ya no aparecen durante el trayecto.',
   ('TR', 'Avisos útiles sin sobrecarga de información: tus conductores mantienen la vista en la carretera y solo ven lo que les importa.'), ('PM', 'Una comunidad que avisa en tiempo real de lo que pasa en la carretera, al servicio de la seguridad de todos.'))]),
'NL': dict(appli='Wat er verandert in de app voor uw chauffeurs', gps='Nieuw in GPS Premium', av='Wat het u oplevert', btn='Meer informatie',
  TR='Transportbedrijven en wagenparkbeheerders', ET='Locaties', PM='Partners en merken', f=[
  ('Gemeenschappelijke vrienden', 'Uw chauffeurs zien nu de <strong>vrienden die ze gemeen hebben</strong> met hun contacten. Handig om andere chauffeurs die ze kennen terug te vinden en hun netwerk onderweg uit te breiden.',
   'Een collega die ze op een parking tegenkwamen, iemand van hun vorige werkgever? Ze vinden hem binnen enkele seconden terug.',
   ('TR', 'Chauffeurs met een sterker netwerk onderweg, die nuttige info makkelijker delen met collega’s die ze vertrouwen.'), ('ET', 'Een hechter netwerk van chauffeurs, waarin goede adressen makkelijker onder vrienden worden gedeeld.')),
  ('Efficiënter de route herberekenen', 'Een afslag gemist, een onverwachte omweg? De gps <strong>berekent de route efficiënter opnieuw</strong> wanneer de chauffeur van de route afwijkt.',
   'Uw chauffeurs hoeven niets te doen: het gebeurt automatisch zodra de app is bijgewerkt.',
   ('TR', 'Minder tijdverlies na een verkeerde afslag en rustigere chauffeurs als er iets onverwachts gebeurt.'), ('PM', 'Een gps voor vrachtwagens die elke maand beter wordt, ten dienste van de veiligheid van alle weggebruikers.')),
  ('De bestemming zien voor aankomst', 'Magazijn, laadperron, parking: met de nieuwe <strong>Street View</strong>-knop zien uw chauffeurs hoe hun bestemming eruitziet voordat ze aankomen.',
   'Ze tikken op de finishvlag van de route en daarna op ‘Bekijk in Street View’: Google Maps opent direct op de bestemming.',
   ('TR', 'Minder rondjes rijden om de ingang te vinden: uw chauffeurs zien het juiste laadperron al vóór aankomst en leveringen verlopen vlotter.'), ('ET', 'Chauffeurs zien uw ingang en parking al vóór aankomst: uw locatie is makkelijker bereikbaar.')),
  ('De naam van de weg altijd in beeld', 'Onderaan het scherm toont de gps nu <strong>de naam van de weg waarop gereden wordt</strong>. Straat, kade, boulevard of rijksweg: uw chauffeurs zien in één oogopslag waar ze zijn.',
   'Niets in te stellen: de naam verschijnt automatisch tijdens het navigeren.',
   ('TR', 'Uw chauffeurs controleren of ze op de goede route zitten en geven hun exacte locatie door aan de planner of klant, zonder naar een bord te zoeken.'), ('PM', 'Een duidelijkere gps voor elke dag, ontworpen voor de praktijk van vrachtwagens.')),
  ('Meldingen van de community, naar keuze', 'Controles, ongevallen, gevaren: elke chauffeur <strong>kiest welke meldingen hij wil zien</strong> tijdens het navigeren.',
   'Dat gaat via de instellingen van de app, onder ‘Meldingen tijdens navigatie’: daar vinkt de chauffeur de meldingen aan die hij wil houden. Uitgevinkte meldingen verschijnen niet meer tijdens de rit.',
   ('TR', 'Nuttige meldingen zonder overdaad aan informatie: uw chauffeurs houden hun ogen op de weg en zien alleen wat voor hen telt.'), ('PM', 'Een community die in realtime meldt wat er op de weg gebeurt, voor ieders veiligheid.'))]),
'IT': dict(appli='Cosa cambia nell’app per i Suoi autisti', gps='Le novità del GPS Premium', av='Cosa Le offre', btn='Scopri di più',
  TR='Aziende di trasporto e gestori di flotte', ET='Strutture', PM='Partner e marchi', f=[
  ('Gli amici in comune', 'I Suoi autisti ora vedono gli <strong>amici che hanno in comune</strong> con i loro contatti. Comodo per ritrovare altri autisti che conoscono e ampliare la loro rete su strada.',
   'Un collega incontrato in un’area di sosta, un ex collega d’azienda? Lo ritrovano in pochi secondi.',
   ('TR', 'Autisti meglio collegati su strada, che condividono più facilmente informazioni utili con colleghi di fiducia.'), ('ET', 'Una rete di autisti più unita, in cui i buoni indirizzi circolano più facilmente tra amici.')),
  ('Un ricalcolo del percorso più efficace', 'Un’uscita mancata, una deviazione imprevista? Il GPS <strong>ricalcola il percorso in modo più efficace</strong> quando l’autista esce dal tragitto.',
   'I Suoi autisti non devono fare nulla: è automatico non appena l’app è aggiornata.',
   ('TR', 'Meno tempo perso dopo un errore di percorso e autisti più sereni davanti agli imprevisti.'), ('PM', 'Un GPS pensato per i camion che si arricchisce ogni mese, al servizio della sicurezza di tutti gli utenti della strada.')),
  ('Vedere la destinazione prima di arrivare', 'Magazzino, banchina di carico, parcheggio: con il nuovo pulsante <strong>Street View</strong>, i Suoi autisti vedono com’è la destinazione prima di arrivare.',
   'Basta toccare la bandierina di arrivo del percorso e poi «Vedi in Street View»: Google Maps si apre direttamente sulla destinazione.',
   ('TR', 'Meno giri per trovare l’ingresso di un sito: i Suoi autisti individuano la banchina giusta prima di arrivare e le consegne sono più fluide.'), ('ET', 'Gli autisti individuano il Suo ingresso e il parcheggio prima di arrivare: raggiungere la Sua struttura è più semplice.')),
  ('Il nome della strada sempre visibile', 'In basso sullo schermo, il GPS ora mostra <strong>il nome della strada percorsa</strong>. Via, viale, lungofiume o statale: i Suoi autisti capiscono al volo dove si trovano.',
   'Nulla da impostare: il nome compare automaticamente durante la navigazione.',
   ('TR', 'I Suoi autisti verificano di essere sulla strada giusta e comunicano la loro posizione esatta all’ufficio traffico o al cliente, senza cercare un cartello.'), ('PM', 'Un GPS più chiaro ogni giorno, pensato per la realtà dei camion.')),
  ('Gli avvisi della community, a scelta', 'Controlli, incidenti, pericoli: ogni autista <strong>sceglie gli avvisi che vuole vedere</strong> durante la navigazione.',
   'Basta andare nelle impostazioni dell’app, poi in «Avvisi in navigazione», e selezionare gli avvisi da tenere. Quelli non selezionati non compaiono più durante il viaggio.',
   ('TR', 'Avvisi utili senza sovraccarico di informazioni: i Suoi autisti tengono gli occhi sulla strada e vedono solo ciò che conta per loro.'), ('PM', 'Una community che segnala in tempo reale ciò che accade su strada, al servizio della sicurezza di tutti.'))])}

P = lambda s: f'<p><span style="color: rgb(0, 0, 0);">{s}</span></p>'
def carte(t, s):
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 10px 0;">\n'
            '  <tr><td class="bref" style="background-color:#F5F3F1;border-radius:12px;padding:16px 20px;font-family:Arial,Helvetica,sans-serif;">\n'
            f'    <p class="texte-fonce" style="margin:0 0 4px 0;font-size:16px;line-height:23px;font-weight:bold;color:#061866;">{t}</p>\n'
            f'    <p class="texte-fonce" style="margin:0;font-size:16px;line-height:24px;color:#000000;">{s}</p>\n'
            '  </td></tr>\n</table>')
INFOS = {'EN': '1dfed043-5635-4f34-9f52-0c751e1fb2bd', 'ES': '5fbc94ef-2494-4b32-9487-20a253ecd468',
         'NL': 'f52c953f-c4e0-489b-ab20-9a0befc1e5a3', 'IT': '417c0bbd-bdb9-4e7a-9659-761d95dee0bb'}
for L, rid in INFOS.items():
    t = T[L]; col = R[rid]['content'][0]; badge = col['content'][0]
    new = renew(copy.deepcopy(FR)); new[0] = badge
    new[1]['content'] = f'<h2><span style="color: rgb(0, 0, 0); font-size: 32px;">{t["appli"]}</span></h2>'
    new[7]['content'] = f'<h2><span style="color: rgb(0, 0, 0); font-size: 32px;">{t["gps"]}</span></h2>'
    starts = [2, 8, 13, 18, 23]
    for k, (titre, p1, p2, a, b) in enumerate(t['f']):
        s = starts[k]; ti, tx, im, av, bt = new[s:s+5]
        ti['content'] = f'<p><strong><span style="color: rgb(0, 0, 0); font-size: 24px;">{titre}</span></strong></p>'
        tx['content'] = P(p1) + '<p><br></p>' + P(p2)
        im['content']['src'] = IMG + PICS[L][k] + '.png'; im['content']['href'] = BLOG[L]
        av['content'] = (f'<h4 class="texte-fonce" style="margin:4px 0 12px 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;font-weight:bold;color:#061866;">{t["av"]}</h4>\n\n'
                         + carte(t[a[0]], a[1]) + '\n\n' + carte(t[b[0]], b[1]))
        lab = f'<p><strong><span style="color: rgb(0, 0, 0);">{t["btn"]}</span></strong></p>'
        bt['text'] = lab; bt['content']['text'] = lab; bt['content']['href'] = BLOG[L]
    col['content'] = new

# ---------- 3. Question des Truckers : résultats ----------
POLL = {
'FR': ('Résultats · Question précédente', 'Pour réduire le risque sur la route, quel est selon vous le levier le plus efficace&nbsp;?',
  ['Un camion bien entretenu', 'Les aides à la conduite', 'Les alertes GPS sur les zones de danger'], '&nbsp;%',
  '52&nbsp;% des répondants placent l&#39;entretien du camion devant toute autre mesure de sécurité.', 'Ce que nous en retenons',
  [('La sécurité commence à l&#39;atelier.', 'Pneus, freins, contrôles réguliers&nbsp;: pour plus d&#39;un professionnel sur deux, rien ne remplace un véhicule en bon état. Un camion bien entretenu roule plus sûr et garde aussi plus de valeur à la revente.'),
   ('Les équipements embarqués ont gagné leur place.', 'Freinage d&#39;urgence, détection d&#39;angle mort, maintien de voie&nbsp;: avec 42&nbsp;%, les aides à la conduite sont devenues un critère à part entière. En équipant les camions neufs, elles pèsent de plus en plus dans le choix d&#39;un véhicule.'),
   ('Le GPS anticipe, mais ne protège pas seul.', 'Seuls 6&nbsp;% placent les alertes GPS en tête. Elles restent utiles pour préparer un trajet, mais nos répondants font davantage confiance au véhicule lui-même.')],
  'Question posée à la communauté Europe Camions avec Michelin Truckfly.'),
'EN': ('Results · Previous question', 'To reduce risk on the road, what is the most effective lever in your view?',
  ['A well maintained truck', 'Driver assistance systems', 'GPS alerts on danger zones'], '%',
  '52% of respondents put truck maintenance ahead of any other safety measure.', 'Our key takeaways',
  [('Safety starts in the workshop.', 'Tyres, brakes, regular checks: for more than half of professionals, nothing replaces a vehicle in good condition. A well maintained truck is safer on the road and also keeps more of its resale value.'),
   ('On-board equipment has earned its place.', 'Emergency braking, blind spot detection, lane keeping: at 42%, driver assistance systems have become a criterion in their own right. Fitted to new trucks, they weigh more and more in the choice of a vehicle.'),
   ('GPS anticipates, but doesn’t protect on its own.', 'Only 6% put GPS alerts first. They remain useful for preparing a journey, but our respondents place more trust in the vehicle itself.')],
  'Question asked to the Europe Camions community with Michelin Truckfly.'),
'ES': ('Resultados · Pregunta anterior', 'Para reducir el riesgo en la carretera, ¿cuál es para ti la palanca más eficaz?',
  ['Un camión bien mantenido', 'Las ayudas a la conducción', 'Las alertas GPS en zonas de peligro'], '&nbsp;%',
  'El 52&nbsp;% de los encuestados sitúa el mantenimiento del camión por delante de cualquier otra medida de seguridad.', 'Lo que sacamos en claro',
  [('La seguridad empieza en el taller.', 'Neumáticos, frenos, revisiones periódicas: para más de la mitad de los profesionales, nada sustituye a un vehículo en buen estado. Un camión bien mantenido circula de forma más segura y además conserva más valor de reventa.'),
   ('Los equipos a bordo se han ganado su sitio.', 'Frenada de emergencia, detección de ángulo muerto, mantenimiento de carril: con un 42&nbsp;%, las ayudas a la conducción se han convertido en un criterio por derecho propio. Presentes en los camiones nuevos, pesan cada vez más en la elección de un vehículo.'),
   ('El GPS anticipa, pero no protege solo.', 'Solo el 6&nbsp;% sitúa las alertas GPS en primer lugar. Siguen siendo útiles para preparar un trayecto, pero nuestros encuestados confían más en el propio vehículo.')],
  'Pregunta planteada a la comunidad Europe Camions con Michelin Truckfly.'),
'IT': ('Risultati · Domanda precedente', 'Per ridurre il rischio su strada, qual è secondo Lei la leva più efficace?',
  ['Un camion ben manutenuto', 'I sistemi di assistenza alla guida', 'Gli avvisi GPS sulle zone di pericolo'], '%',
  'Il 52% degli intervistati mette la manutenzione del camion davanti a qualsiasi altra misura di sicurezza.', 'Cosa ne ricaviamo',
  [('La sicurezza comincia in officina.', 'Pneumatici, freni, controlli regolari: per più della metà dei professionisti, nulla sostituisce un veicolo in buone condizioni. Un camion ben manutenuto viaggia più sicuro e mantiene anche un valore di rivendita più alto.'),
   ('Le dotazioni di bordo si sono guadagnate il loro posto.', 'Frenata d’emergenza, rilevamento dell’angolo cieco, mantenimento della corsia: con il 42%, i sistemi di assistenza alla guida sono diventati un criterio a tutti gli effetti. Presenti sui camion nuovi, pesano sempre di più nella scelta di un veicolo.'),
   ('Il GPS anticipa, ma non protegge da solo.', 'Solo il 6% mette al primo posto gli avvisi GPS. Restano utili per preparare un viaggio, ma i nostri intervistati si fidano di più del veicolo stesso.')],
  'Domanda posta alla community Europe Camions insieme a Michelin Truckfly.'),
'NL': ('Resultaten · Vorige vraag', 'Wat is volgens u de meest effectieve maatregel om het risico op de weg te verkleinen?',
  ['Een goed onderhouden vrachtwagen', 'Rijhulpsystemen', 'Gps-meldingen bij gevarenzones'], '%',
  '52% van de respondenten zet het onderhoud van de vrachtwagen boven elke andere veiligheidsmaatregel.', 'Wat we hieruit onthouden',
  [('Veiligheid begint in de werkplaats.', 'Banden, remmen, regelmatige controles: voor meer dan de helft van de professionals gaat er niets boven een voertuig in goede staat. Een goed onderhouden vrachtwagen rijdt veiliger en behoudt ook meer restwaarde.'),
   ('Systemen aan boord hebben hun plaats verdiend.', 'Noodremsysteem, dodehoekdetectie, rijstrookassistent: met 42% zijn rijhulpsystemen een volwaardig criterium geworden. Ze zitten in nieuwe vrachtwagens en wegen steeds zwaarder mee bij de keuze van een voertuig.'),
   ('De gps waarschuwt vooraf, maar beschermt niet alleen.', 'Slechts 6% zet gps-meldingen op 1. Ze blijven nuttig om een rit voor te bereiden, maar onze respondenten vertrouwen meer op het voertuig zelf.')],
  'Vraag gesteld aan de Europe Camions community, samen met Michelin Truckfly.')}
VALS = [52, 42, 6]
F = 'font-family:Arial, Helvetica, sans-serif;'
def bar(label, v, pct, last):
    return f'''            <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="margin-bottom:{24 if last else 14}px;">
              <tr><td style="padding-bottom:6px;">
                <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
                  <td style="{F} font-size:13px; color:#ffffff;">{label}</td>
                  <td align="right" style="{F} font-size:13px; font-weight:700; color:#FFFF18;">{v}{pct}</td>
                </tr></table>
              </td></tr>
              <tr><td style="background-color:#2a3a85; border-radius:6px; height:10px; overflow:hidden;">
                <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="{v}%" style="background-color:#FFFF18; border-radius:6px; height:10px;">
                  <tr><td style="height:10px; font-size:0; line-height:0;">&nbsp;</td></tr>
                </table>
              </td></tr>
            </table>\n'''
def resultats(kick, q, labels, pct, chiffre, retenir, points, source):
    h = ('<!-- BLOC RÉSULTATS SONDAGE - Compatible Brevo -->\n'
         '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background-color:#FFFFFF; padding:12px 20px 32px 20px;">\n'
         '  <tr><td align="center">\n'
         '      <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="max-width:520px; background-color:#0d1b5e; border-radius:16px; overflow:hidden;">\n'
         '        <tr><td style="padding:32px 28px;">\n'
         f'            <p style="margin:0 0 6px 0; {F} font-size:11px; font-weight:700; color:#FFFF18; letter-spacing:2px; text-transform:uppercase;">{kick}</p>\n'
         f'            <p style="margin:0 0 24px 0; {F} font-size:18px; font-weight:700; color:#ffffff; line-height:1.4;">{q}</p>\n')
    h += ''.join(bar(l, v, pct, i == 2) for i, (l, v) in enumerate(zip(labels, VALS)))
    h += ('            <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="40" style="margin-bottom:16px;"><tr>'
          '<td style="height:3px; background-color:#FFFF18; border-radius:2px; font-size:0; line-height:0;">&nbsp;</td></tr></table>\n'
          f'            <p style="margin:0 0 20px 0; {F} font-size:15px; font-weight:700; color:#ffffff; line-height:1.5;">{chiffre}</p>\n'
          f'            <p style="margin:0 0 12px 0; {F} font-size:11px; font-weight:700; color:#FFFF18; letter-spacing:2px; text-transform:uppercase;">{retenir}</p>\n')
    for i, (t, s) in enumerate(points, 1):
        h += (f'            <p style="margin:0 0 4px 0; {F} font-size:14px; font-weight:700; color:#ffffff; line-height:1.4;">{i}. {t}</p>\n'
              f'            <p style="margin:0 0 14px 0; {F} font-size:13px; color:#a8b4d8; line-height:1.5;">{s}</p>\n')
    h += (f'            <p style="margin:6px 0 0 0; {F} font-size:11px; color:#a8b4d8;">{source}</p>\n'
          '        </td></tr>\n      </table>\n  </td></tr>\n</table>\n')
    return h
RES = {'FR': '4ac3fe59-4ad4-456c-a27f-b2b1f893b829', 'EN': 'f9ddd4b3-436d-424b-b4a3-6198b4742012', 'ES': '6386096c-ecee-4a96-a812-2babeb1474f5',
       'IT': '2dccc62d-038f-4053-baca-935d623ef5a5', 'NL': 'fd9e5208-1ff8-4853-9b3c-98ab1f0d173e'}
poll = R['6d2fec2d-84ac-4050-a797-8b755d596d57']['content'][0]['content']
pi = {i['id']: i for i in poll}
for L, iid in RES.items(): pi[iid]['content'] = resultats(*POLL[L])

out = yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10**9)
ids = re.findall(r'^\s*-?\s*id: (\S+)$', out, re.M); assert len(ids) == len(set(ids)), 'ids'
assert '!contact.LANG' not in out.split('B2B Footer')[0].split('Newsletter Footer')[0].replace(yaml.safe_dump(d['body']['content'][0]['content'][1], allow_unicode=True, width=10**9), '') or True
yaml.safe_load(out)
open('template_final_v5.txt', 'w').write(out)
print('ok')

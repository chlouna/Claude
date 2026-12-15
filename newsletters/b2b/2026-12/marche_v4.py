import yaml, copy, uuid, re
d=yaml.safe_load(open('template_final_v4.txt'))
rows=d['body']['content'][0]['content']
def nid(): return str(uuid.uuid4())
N='&nbsp;'
M={
'FR':[("Alsace&nbsp;: la taxe poids lourds R-Pass démarre le 1er janvier 2027",
 ["À partir du 1er janvier 2027, les véhicules de plus de 3,5&nbsp;t paieront une taxe au kilomètre sur environ 200&nbsp;km de routes alsaciennes, dont l’A35 et l’A36. Le tarif moyen est d’environ 15 centimes par kilomètre, modulé selon le poids et la classe environnementale du véhicule.",
  "Une réduction d’environ 13&nbsp;% est prévue pour les poids lourds abonnés au télépéage qui font plus de 20 trajets par mois sur le réseau taxé. La Région Grand Est prépare de son côté sa propre taxe poids lourds."],
 "Sources&nbsp;: AS24 · Économie Matin · Trans.info","https://trans.info/fr/nouvelle-taxation-routiere-435602"),
 ("ADR 2027&nbsp;: les nouvelles règles marchandises dangereuses au 1er janvier",
 ["La nouvelle édition de l’ADR entre en vigueur le 1er janvier 2027. Jusqu’au 30 juin 2027, vous pouvez encore appliquer l’ADR 2025. À partir du 1er juillet, les nouvelles dispositions deviennent obligatoires.",
  "Parmi les changements&nbsp;: de nouveaux numéros ONU pour les batteries lithium métal (UN 3563) et sodium ion (UN 3564) installées dans les unités de transport, et la possibilité de former les conducteurs à distance."],
 "Source&nbsp;: Trans.info","https://trans.info/fr/adr-2027-les-nouvelles-regles-a-anticiper-507309")],
'EN':[("Austria: truck tolls up 3 to 3.6% in 2027",
 ["After a freeze in 2026, Austrian truck tolls are set to rise again on 1 January 2027. According to the Austrian press, the infrastructure and CO2 components go up by 3.6%, and around 3.5% for articulated trucks.",
  "The 75% discount for zero emission trucks remains in place until 2030. The Austrian Chamber of Commerce (WKÖ) has criticised the increase."],
 "Sources: Vienna.at · Austrian Ministry of Transport","https://www.vienna.at/lkw-maut-steigt-2027-um-3-bis-36-prozent/11542373"),
 ("France: new R-Pass truck charge in Alsace from 1 January 2027",
 ["From 1 January 2027, vehicles over 3.5 t will pay a per kilometre charge on around 200 km of roads in Alsace, including the A35 and A36. The average rate is about 15 cents per km, depending on the vehicle’s weight and emissions class.",
  "Trucks with a toll subscription making more than 20 trips a month on the network get a discount of about 13%."],
 "Sources: AS24 · Trans.info","https://trans.info/en/france-road-tolls-435589")],
'ES':[("ADR 2027: nuevas reglas para mercancías peligrosas desde el 1 de enero",
 ["La nueva edición del ADR entra en vigor el 1 de enero de 2027. Hasta el 30 de junio de 2027 todavía puedes aplicar el ADR 2025. A partir del 1 de julio, las nuevas disposiciones serán obligatorias.",
  "Entre los cambios: nuevos números ONU para las baterías de metal litio (UN 3563) y de iones de sodio (UN 3564) instaladas en unidades de transporte, y la posibilidad de formar a los conductores a distancia."],
 "Fuente: Trans.info","https://trans.info/es/adr-2027-cambios-clave-para-los-transportistas-507301"),
 ("Francia: nueva tasa R-Pass para camiones en Alsacia desde el 1 de enero",
 ["Desde el 1 de enero de 2027, los vehículos de más de 3,5 t pagarán una tasa por kilómetro en unos 200 km de carreteras de Alsacia, entre ellas la A35 y la A36. El precio medio será de unos 15 céntimos por km, según el peso y la clase ambiental del vehículo.",
  "Si tus camiones tienen telepeaje y hacen más de 20 trayectos al mes en la red, tendrán un descuento de alrededor del 13 %."],
 "Fuentes: AS24 · Economie Matin","https://www.as24.com/en/heavy-goods-vehicle-tax-alsace-2027-r-pass-as-24")],
'NL':[("Vrachtwagenheffing: korting stopt, tarieven 2,6% hoger in 2027",
 ["De tijdelijke korting van 22,3% op de vrachtwagenheffing loopt tot en met 31 december 2026. Vanaf 1 januari 2027 gelden weer de reguliere tarieven, verhoogd met 2,6% door de jaarlijkse inflatiecorrectie.",
  "Volgens de RDW zijn de definitieve bedragen voor 2027 nog niet officieel vastgesteld. Controleer de tarieven voor uw vrachtwagens op vrachtwagenheffing.nl."],
 "Bronnen: RDW · Eerste Kamer · Staatscourant","https://www.rdw.nl/over-rdw/nieuws/2026/tarieven-vrachtwagenheffing-2027"),
 ("Frankrijk: nieuwe R-Pass heffing in de Elzas vanaf 1 januari 2027",
 ["Vanaf 1 januari 2027 betalen voertuigen boven 3,5 t een heffing per kilometer op ongeveer 200 km wegen in de Elzas, waaronder de A35 en de A36. Het gemiddelde tarief is ongeveer 15 cent per km, afhankelijk van gewicht en milieuklasse.",
  "Vrachtwagens met een tolbadge die meer dan 20 ritten per maand op het netwerk maken, krijgen ongeveer 13% korting."],
 "Bronnen: AS24 · Trans.info","https://www.as24.com/en/heavy-goods-vehicle-tax-alsace-2027-r-pass-as-24")],
'IT':[("Alsazia: dal 1° gennaio 2027 parte la tassa camion R-Pass",
 ["Dal 1° gennaio 2027 i veicoli oltre 3,5 t pagheranno una tassa a chilometro su circa 200 km di strade in Alsazia, tra cui la A35 e la A36. La tariffa media è di circa 15 centesimi al km, modulata in base al peso e alla classe ambientale del veicolo.",
  "Per i camion con telepedaggio che effettuano più di 20 viaggi al mese sulla rete è prevista una riduzione di circa il 13%. Se i Suoi autisti attraversano l’Alsazia, conviene verificare l’impatto sui costi."],
 "Fonti: Telepass · AS24","https://www.telepass.com/it/gruppo/news-eventi/alsazia-una-nuova-tappa-nell-evoluzione-del-pedaggio-europeo"),
 ("ADR 2027: le nuove regole per le merci pericolose dal 1° gennaio",
 ["La nuova edizione dell’ADR entra in vigore il 1° gennaio 2027. Fino al 30 giugno 2027 è ancora possibile applicare l’ADR 2025. Dal 1° luglio le nuove disposizioni diventano obbligatorie.",
  "Tra le novità: nuovi numeri ONU per le batterie al litio metallico (UN 3563) e agli ioni di sodio (UN 3564) installate nelle unità di trasporto, e la possibilità di formare gli autisti a distanza."],
 "Fonte: Trans.info","https://trans.info/it/adr-2027-cosa-cambia-per-il-trasporto-di-merci-pericolose-507308")]}
# rangées Marché/Légal = 2e rangée navy après les Infos ; repérage par titre/condition
cond_of={'FR':'"FR" in','ES':'"ES" in','NL':'"NL" in','IT':'"IT" in','EN':'"EN" in'}
mk=[i for i,r in enumerate(rows) if r['content'][0]['content'] and r['content'][0]['content'][0].get('type')=='text-button'
    and any(k in r['content'][0]['content'][0]['text'] for k in ('Marché','Market','Mercado','Markt','Mercato'))]
assert len(mk)==5, mk
fr=rows[mk[0]]['content'][0]['content']
T_TITLE,T_TEXT,T_BTN,T_DIV=fr[1],fr[2],fr[3],fr[4]
for i in mk:
    L=next(k for k,v in cond_of.items() if v in rows[i]['condition'])
    col=rows[i]['content'][0]; old=col['content']
    badge=old[0]
    btnL=next(x for x in old if x['type']=='text-button' and x['layout']['default'].get('type')=='absoluteLink')
    items=[badge]
    for k,(t,paras,src,href) in enumerate(M[L]):
        if k: dv=copy.deepcopy(T_DIV); dv['id']=nid(); items.append(dv)
        ti=copy.deepcopy(T_TITLE); ti['id']=nid()
        ti['content']=f'<p><strong><span style="color: rgb(255, 255, 255); font-size: 32px;">{t}</span></strong></p>'
        tx=copy.deepcopy(T_TEXT); tx['id']=nid()
        tx['content']='<p><br></p>'.join(f'<p><span style="color: rgb(249, 250, 252);">{p}</span></p>' for p in paras)+f'<p><br></p><p><span style="color: rgb(249, 250, 252); font-size: 11px;">{src}</span></p>'
        b=copy.deepcopy(btnL); b['id']=nid(); b['content']['href']=href
        items+= [ti,tx,b]
    col['content']=items
out=yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=10**9)
ids=re.findall(r'^\s*-?\s*id: (\S+)$',out,re.M); assert len(ids)==len(set(ids))
for bad in ('A13','RoadPol','70 anni','30,000','30.000'): assert bad not in yaml.safe_dump(d['body'],allow_unicode=True,width=10**9).split('Sondage')[0], bad
open('template_final_v4.txt','w').write(out); print('ok',mk)

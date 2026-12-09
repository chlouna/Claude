import yaml, copy, uuid, re, sys
sys.path.insert(0,'.')
src=open('infos_truckfly.py').read()
ns={}; exec(src.split('def P(')[0], ns)   # récupère T et BLOG sans regénérer les HTML
T,BLOG=ns['T'],ns['BLOG']
d=yaml.safe_load(open('template_user_v2.yaml'))
rows=d['body']['content'][0]['content']
nv=yaml.safe_load(open('../../nouveautes/2026-11/template_final_v9.txt'))['body']['content'][0]['content']
def nid(): return str(uuid.uuid4())
def newids(n):
    if isinstance(n,dict):
        if 'id' in n: n['id']=nid()
        for v in n.values(): newids(v)
    elif isinstance(n,list):
        for v in n: newids(v)
    return n
def imgs(n,acc):
    if isinstance(n,dict):
        if n.get('type')=='image': acc.append(n)
        for v in n.values(): imgs(v,acc)
    elif isinstance(n,list):
        for v in n: imgs(v,acc)
    return acc
LANGS=['FR','IT','ES','EN','NL']
NVROW={'amis':17,'sv':32,'rue':37,'alertes':42}   # +index langue FR,IT,ES,EN,NL
def nvimg(key,L):
    im=copy.deepcopy(imgs(nv[NVROW[key]+LANGS.index(L)],[])[0]); im.pop('condition',None)
    im['content']['href']=BLOG[L]; return newids(im)
before_src=set(i['content']['src'] for i in imgs(d,[]))

# 1. Objet
SUBJ={'FR':'Merci pour 2026 et ce qui arrive en 2027','EN':"Thank you for 2026, and what's coming in 2027",
 'ES':'Gracias por 2026 y lo que llega en 2027','IT':'Grazie per il 2026 e cosa arriva nel 2027','NL':'Bedankt voor 2026 en wat 2027 brengt'}
COND={'FR':'"FR" in contact.LANG','ES':'"ES" in contact.LANG','IT':'"IT" in contact.LANG','NL':'"NL" in contact.LANG',
 'EN':'( "EN" in contact.LANG ) or ( ( contact.LANG != "FR" ) and ( contact.LANG != "ES" ) and ( contact.LANG != "NL" ) and ( contact.LANG != "IT" ) )'}
d['subject']=' '.join('{% if '+COND[L]+' %}'+SUBJ[L]+'{% endif %}' for L in ['FR','EN','ES','IT','NL'])

# 2. Éditos EN ES NL IT
ED={
'EN':("Thank you for sharing the road with us in 2026",["Hello,","2026 is drawing to a close. Thank you for your trust and for everything we have built together this year.","Every day, your drivers have been able to rely on Michelin Truckfly to find suitable stops, plan their journeys and share useful information with the whole community.","In 2027, we will keep developing the app and our solutions to make everyday fleet management simpler, with the same ambition: reliable information for those on the road.","The whole Michelin Truckfly team wishes you a wonderful festive season and a very happy 2027."]),
'ES':("Gracias por recorrer 2026 con nosotros",["Hola:","2026 llega a su fin. Gracias por tu confianza y por todo lo que hemos construido juntos este año.","Cada día, tus conductores han podido contar con Michelin Truckfly para encontrar paradas adecuadas, preparar sus rutas y compartir información útil con toda la comunidad.","En 2027 seguiremos haciendo evolucionar la app y nuestras soluciones para simplificar el día a día de las flotas, con la misma ambición: una información fiable, al servicio de quienes están en la carretera.","Todo el equipo de Michelin Truckfly te desea unas felices fiestas y un excelente 2027."]),
'NL':("Bedankt dat u in 2026 met ons onderweg was",["Goedendag,","2026 loopt ten einde. Bedankt voor uw vertrouwen en voor alles wat we dit jaar samen hebben opgebouwd.","Elke dag konden uw chauffeurs op Michelin Truckfly rekenen om geschikte stopplaatsen te vinden, hun ritten voor te bereiden en nuttige informatie te delen met de hele community.","In 2027 blijven we de app en onze oplossingen verder ontwikkelen om het dagelijkse werk van vloten eenvoudiger te maken, met dezelfde ambitie: betrouwbare informatie voor iedereen die onderweg is.","Het hele Michelin Truckfly-team wenst u fijne feestdagen en een uitstekend 2027."]),
'IT':("Grazie per aver percorso il 2026 al nostro fianco",["Buongiorno,","Il 2026 volge al termine. Grazie per la Sua fiducia e per tutto ciò che abbiamo costruito insieme quest’anno.","Ogni giorno, i Suoi autisti hanno potuto contare su Michelin Truckfly per trovare soste adatte, preparare i loro viaggi e condividere informazioni utili con tutta la community.","Nel 2027 continueremo a far evolvere l’app e le nostre soluzioni per semplificare la gestione quotidiana delle flotte, con la stessa ambizione: un’informazione affidabile, al servizio di chi è su strada.","Tutto il team Michelin Truckfly Le augura buone feste e un ottimo 2027."])}
SP='<span style="color: rgb(0, 0, 0);">{}</span>'
for L,i in {'EN':4,'ES':5,'NL':6,'IT':7}.items():
    items=rows[i]['content'][0]['content']
    title,body=ED[L]
    items[1]['content']='<h1 class="default-heading1"><br></h1><h1 class="default-heading1"><strong><span style="color: rgb(0, 0, 0);">'+title+'</span></strong></h1>'
    items[2]['content']='<p><br></p>'.join('<p>'+SP.format(p)+'</p>' for p in body)

# 3. Sommaires sans événements
def som(parts):
    out=[]
    for k,(t,s) in enumerate(parts):
        n=['I','II','III'][k]
        out.append(f'<p><span style="color: rgb(0, 0, 0); font-size: 20px;"><strong>{n}. {t}</strong></span></p><p><span style="color: rgb(0, 0, 0);">{s}</span></p>')
    return '<p><br></p>'.join(out)
SOM={8:[("Infos Michelin Truckfly","Nos actualités, nouveautés et temps forts"),("Infos Marché/Légal","Les évolutions et informations à connaître dans le secteur"),("La question des Truckers","Une question, une réponse et les conseils de notre communauté")],
 9:[("Michelin Truckfly News","Our news, updates and highlights"),("Market / Legal Information","Updates and key information to know about the industry"),("The Truckers’ Question","One question, one answer and advice from our community")],
 11:[("Michelin Truckfly Nieuws","Ons nieuws, nieuwigheden en hoogtepunten"),("Info Markt/Recht","Het belangrijkste nieuws uit de sector dat u moet weten"),("De vraag van de Truckers","Eén vraag, één antwoord en advies van onze community")]}
for i,p in SOM.items(): rows[i]['content'][0]['content'][1]['content']=som(p)

# 4. Infos Michelin Truckfly
F='font-family:Arial, Helvetica, sans-serif;'
def txt(html,pt='15px',pb='0px'):
    return {'id':nid(),'title':'Text','type':'text','layout':{'320px':{'width':'100%'},'default':{'align':'left','groupPadding':False,'padding-bottom':pb,'padding-top':pt,'text-align':'left','text-valign':'top','valign':'top','width':'100%'}},'content':html}
def raw(html,pt='10px',pb='5px'):
    return {'id':nid(),'title':'HTML','type':'raw-html','layout':{'320px':{},'default':{'padding-bottom':pb,'padding-top':pt,'width':'100%'}},'content':html}
def pill(x):
    return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td style="background-color:#061866; border-radius:20px; padding:6px 16px; {F} font-size:15px; font-weight:700; color:#FFFFFF;">{x}</td></tr></table>'
def teaser(t):
    tt=t['tt'].replace('<strong>','<strong style="color:#FFFFFF;">')
    return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td style="background-color:#061866; border-radius:12px; padding:20px 22px;"><p style="margin:0 0 8px 0; {F} font-size:18px; line-height:1.3; font-weight:700; color:#FFFF1A;">{t["t"]}</p><p style="margin:0; {F} font-size:16px; line-height:1.6; color:#FFFFFF;">{tt}</p></td></tr></table>'
def p(x): return f'<p><span style="color: rgb(0, 0, 0);">{x}</span></p>'
INFO={'FR':17,'EN':18,'ES':19,'NL':20,'IT':21}
removed=[]
for L,i in INFO.items():
    t=T[L]; col=rows[i]['content'][0]; old=col['content']
    badge=old[0]
    btn=next(x for x in old if x['type']=='text-button' and x['layout']['default'].get('type')=='absoluteLink')
    oi=[x for x in old if x['type']=='image']
    profil=copy.deepcopy(oi[1]); profil['content']['href']=BLOG[L]
    rue=nvimg('rue',L)
    if L=='FR':
        # la maquette « nom de la voie » choisie par Louna dans Brevo (posée sous le texte nom de voie)
        rue=copy.deepcopy(oi[1]); rue['id']=nid(); rue['content']['href']=BLOG[L]
        profil['content']['src']='https://img.mailinblue.com/4222425/images/content_library/original/6ad731c64646ada7d9880205.png'
        profil['layout']['default'].update({'canvas-height':'438px','width':'39%'})
    removed+= [x['content']['src'] for k,x in enumerate(oi) if k!=1]
    b=copy.deepcopy(btn); b['id']=nid(); b['content']['href']=BLOG[L]
    bt=f'<p><strong><span style="color: rgb(0, 0, 0);">{t["btn"]}</span></strong></p>'
    b['text']=bt; b['content']['text']=bt
    title={'id':nid(),'moduleName':'text-title','title':'Title','type':'text','layout':{'320px':{'width':'100%'},'default':{'align':'left','padding-top':'15px','text-align':'left','text-valign':'top','valign':'top','width':'100%'}},
           'content':f'<h2 class="default-heading2"><span style="color: rgb(0, 0, 0);"><strong>{t["title"]}</strong></span></h2>'}
    col['content']=[badge,title,txt(p(t['intro'])),
        raw(pill(t['h1']),'20px'),
        txt(p(t['a'][0])), nvimg('amis',L),
        txt(p(t['a'][1])), profil,
        raw(pill(t['h2']),'20px'),
        txt(p(t['b'][0])), nvimg('sv',L),
        txt(p(t['b'][1])), rue,
        txt(p(t['b'][2])),
        txt(p(t['b'][3])), nvimg('alertes',L),
        raw(teaser(t),'20px','10px'), b]

# 5. Événements retirés (salons passés au 15/12) : rangées 14, 15, 16
ev=[rows[k]['title'] for k in (14,15,16)]
for k in (16,15,14): del rows[k]

out=yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=10**9)
ids=re.findall(r'^\s*-?\s*id: (\S+)$',out,re.M); assert len(ids)==len(set(ids)),'ids'
assert '!contact.LANG' not in d['subject']
after=set(i['content']['src'] for i in imgs(d,[]))
open('template_final_v2.txt','w').write(out)
print('rangées',len(rows)); print('images retirées',sorted(before_src-after)); print('images ajoutées',len(after-before_src))

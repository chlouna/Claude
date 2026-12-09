import yaml, copy, uuid
d = yaml.safe_load(open('template_final.txt'))
rows = d['body']['content'][0]['content']
NB = '&nbsp;'
FB = 'https://www.facebook.com/groups/truckfly?locale=fr_FR'
imgs_avant = [str(x) for x in d.__repr__().split("'src': ")[1:]]

# 1. Sommaire : point 4
prog = rows[5]['content'][0]['content'][0]
fin = '<strong>Dernier rappel' + NB + ': fermé pendant les fêtes' + NB + '?</strong></span></p>'
assert fin in prog['content']
prog['content'] = prog['content'].replace(fin, fin +
  '<p><span style="color: rgb(6, 24, 102);"><br></span></p>'
  '<p><span style="color: rgb(6, 24, 102);"><strong>4.' + NB + '</strong><strong>Communauté' + NB + ': rejoignez le groupe Facebook Michelin Truckfly</strong></span></p>')

# 2. Nouvelle section sur le modèle de la section Awards (fond clair, étiquette navy, bouton navy)
assert rows[6]['content'][0]['content'][1]['title'] == 'Titre'
sec = copy.deepcopy(rows[6])
col = sec['content'][0]
tag, titre, para, _img, btn = col['content']
tag['content'] = '<p><span style="color: rgb(245, 243, 241);"><strong>Communauté</strong></span></p>'
titre['content'] = '<h2 class="default-heading2"><span style="color:rgb(6, 24, 102);font-size:24px;">Rejoignez le groupe Facebook Michelin Truckfly</span></h2>'
s = '<p class="default"><span style="color: rgb(0, 0, 0);">{}</span></p>'
para['content'] = (
  s.format('Michelin Truckfly a son <strong>groupe Facebook</strong>. C’est un bon endroit pour faire parler de votre établissement.') +
  '<p class="default"><br></p>' +
  s.format('<strong>Vous pouvez y partager' + NB + ':</strong>') +
  '<ul><li style="color: rgb(0, 0, 0);">vos ouvertures et vos horaires des fêtes</li>'
  '<li style="color: rgb(0, 0, 0);">votre menu du jour</li>'
  '<li style="color: rgb(0, 0, 0);">vos nouveautés et vos événements</li></ul>' +
  '<p class="default"><br></p>' +
  s.format('<strong>Votre levier' + NB + ':</strong> rejoignez le groupe et publiez une photo de votre établissement ou de votre menu.'))
for b in (btn,):
    t = '<p><span style="color: rgb(255, 255, 255);"><strong>Je rejoins le groupe</strong></span></p>'
    b['text'] = t; b['content'].update(text=t, href=FB, title='Groupe Facebook Michelin Truckfly')
    b['layout']['default'].update({'data-href': FB, 'data-placeholder-href': FB})
col['content'] = [tag, titre, para, btn]   # pas d'image : à ajouter dans Brevo si besoin
sec['title'] = 'Groupe Facebook'
def newids(o):
    if isinstance(o, dict):
        if 'id' in o: o['id'] = str(uuid.uuid4())
        for v in o.values(): newids(v)
    elif isinstance(o, list):
        for v in o: newids(v)
newids(sec)
assert rows[9]['layout']['default']['background-color'] == '#061866'
rows.insert(10, sec)

ids = []
def walk(o):
    if isinstance(o, dict):
        if 'id' in o: ids.append(o['id'])
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(d); assert len(ids) == len(set(ids))
open('template_final.txt', 'w').write(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10**9))
print('ok')

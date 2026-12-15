# Section FR « Infos Michelin Truckfly » : textes repris de la Nouveautés Trucker, réécrits en B2B (vous).
# Recalcul d'itinéraire placé en 1er dans les nouveautés GPS Premium. Images gardées.
import yaml, copy, uuid
d = yaml.safe_load(open('template_user_v3.yaml'))
rows = d['body']['content'][0]['content']
row = next(r for r in rows if r['id'] == '204f72d8-b339-437b-8d21-b69b427dce95')
items = row['content'][0]['content']
by = {i['id']: i for i in items}
nid = lambda: str(uuid.uuid4())
BLOG = 'https://www.truckfly.com/blog/fr/navigation-poids-lourds/nouveaut%C3%A9s-fonctionnalit%C3%A9s/nouveautes-michelin-truckfly-street-view-amis-en-commun-alertes/'

def titre(base, t, size=24):
    b = copy.deepcopy(base); b['id'] = nid()
    b['content'] = f'<p><strong><span style="color: rgb(0, 0, 0); font-size: {size}px;">{t}</span></strong></p>'
    return b

def texte(base, html):
    b = copy.deepcopy(base); b['content'] = html; return b

P = lambda s: f'<p><span style="color: rgb(0, 0, 0);">{s}</span></p>'
BR = '<p><br></p>'

def carte(t, s):
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 10px 0;">\n'
            '  <tr><td class="bref" style="background-color:#F5F3F1;border-radius:12px;padding:16px 20px;font-family:Arial,Helvetica,sans-serif;">\n'
            f'    <p class="texte-fonce" style="margin:0 0 4px 0;font-size:16px;line-height:23px;font-weight:bold;color:#061866;">{t}</p>\n'
            f'    <p class="texte-fonce" style="margin:0;font-size:16px;line-height:24px;color:#000000;">{s}</p>\n'
            '  </td></tr>\n</table>')

def avantages(base, a, b):
    x = copy.deepcopy(base)
    x['content'] = ('<h4 class="texte-fonce" style="margin:4px 0 12px 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;font-weight:bold;color:#061866;">Ce que ça vous apporte</h4>\n\n'
                    + carte(*a) + '\n\n' + carte(*b))
    return x

def bouton(base, href, label='En savoir plus'):
    x = copy.deepcopy(base); x['content']['href'] = href
    t = f'<p><strong><span style="color: rgb(0, 0, 0);">{label}</span></strong></p>'
    x['text'] = t; x['content']['text'] = t
    return x

def image(base, href, src=None):
    x = copy.deepcopy(base); x['content']['href'] = href
    if src: x['content']['src'] = src
    return x

TR = 'Transporteurs et gestionnaires de flotte'
ET = 'Établissements'
PM = 'Partenaires et marques'

badge = by['3cf22a62-2e59-4aba-958c-ee15b3943011']
h_appli = by['d163d758-5a9f-4ba4-866a-1740efb5c162']
t_base = by['401330d9-7745-47ef-bcab-72093ae8dd83']

# Amis en commun
amis_txt = texte(by['fe7db2a4-96c8-4698-8eb7-a32011850851'],
    P('Vos conducteurs voient maintenant les <strong>amis qu&#39;ils ont en commun</strong> avec leurs contacts. Pratique pour repérer d&#39;autres chauffeurs qu&#39;ils connaissent et agrandir leur réseau sur la route.') + BR +
    P('Un collègue croisé sur une aire, un ancien de l&#39;entreprise ? Ils le retrouvent en quelques secondes.'))
amis_img = image(by['6542bba5-6839-4251-9d94-15d7bbf85fcc'], BLOG)
amis_av = avantages(by['fdb067fa-3edf-45f0-bca0-033529e8dd63'],
    (TR, 'Des conducteurs mieux entourés sur la route, qui partagent plus facilement les infos utiles avec des collègues de confiance.'),
    (ET, 'Un réseau de conducteurs plus soudé, où les bonnes adresses circulent plus facilement entre amis.'))
amis_bt = bouton(by['095c9921-a5f3-4d7c-b96c-8e1a46687b5b'], BLOG)

# Recalcul (1er du GPS Premium)
rec_txt = texte(by['51f7b571-4c34-41e7-af1c-761afa70ad0e'],
    P('Une sortie ratée, un détour imprévu ? Le GPS <strong>recalcule l&#39;itinéraire plus efficacement</strong> en cas d&#39;écart de route.') + BR +
    P('Rien à faire pour vos conducteurs : c&#39;est automatique dès que l&#39;appli est à jour.'))
rec_img = image(by['483c2ab5-32f0-48cd-b66e-ba6895e69fde'], BLOG)
rec_av = avantages(by['7413424d-98fb-465e-801c-e87452ef6507'],
    (TR, 'Moins de temps perdu après une erreur de parcours et des conducteurs plus sereins quand l&#39;imprévu arrive.'),
    (PM, 'Un GPS pensé pour les poids lourds qui s&#39;enrichit chaque mois, au service de la sécurité de tous les usagers de la route.'))
rec_bt = bouton(by['7570573b-e916-4c50-8371-aabd399b11d3'], BLOG)

# Street View
sv_txt = texte(by['b8063335-ab00-4b02-9dd2-2d00e584e4ab'],
    P('Entrepôt, quai de livraison, parking : avec le nouveau bouton <strong>Street View</strong>, vos conducteurs voient à quoi ressemble leur destination avant d&#39;arriver.') + BR +
    P('Il suffit d&#39;appuyer sur le drapeau d&#39;arrivée de l&#39;itinéraire, puis sur « Voir en Street View » : Google Maps s&#39;ouvre directement sur la destination.'))
sv_img = image(by['4c6baa87-8698-444e-8a0d-73d6862aba1b'], BLOG)
sv_av = avantages(by['0e2567d0-ffa5-4e24-8422-323a8406e573'],
    (TR, 'Moins de tours pour trouver l&#39;entrée d&#39;un site : vos conducteurs repèrent le bon quai avant d&#39;arriver et les livraisons sont plus fluides.'),
    (ET, 'Les conducteurs repèrent votre entrée et votre parking avant d&#39;arriver : l&#39;accès à votre établissement est plus simple.'))
sv_bt = bouton(by['372ebd99-8f36-45ca-b139-ce584a1a34c4'], BLOG)

# Nom de la voie
rue_txt = texte(by['627030ab-b509-407e-83da-f06b14dae358'],
    P('En bas de l&#39;écran, le GPS affiche maintenant <strong>le nom de la voie empruntée</strong>. Rue, quai, boulevard ou nationale : vos conducteurs savent en un coup d&#39;œil où ils se trouvent.') + BR +
    P('Rien à régler : le nom s&#39;affiche automatiquement pendant la navigation.'))
rue_img = image(by['2bc08d4a-2bf0-4217-8f0b-4513189bb359'], BLOG)
rue_av = avantages(by['71a55b3d-650c-454d-aadf-9d9352abcff7'],
    (TR, 'Vos conducteurs vérifient qu&#39;ils sont sur la bonne route et donnent leur position exacte à l&#39;exploitation ou au client, sans chercher un panneau.'),
    (PM, 'Un GPS plus lisible au quotidien, pensé pour la réalité des poids lourds.'))
rue_bt = bouton(by['c699e645-bddf-472b-a6a4-594a43c46402'], BLOG)

# Alertes
al_txt = texte(by['6eb5e996-f87b-4bc2-b098-b07f8d021f4b'],
    P('Contrôles, accidents, dangers : chaque conducteur <strong>choisit les alertes qu&#39;il veut voir</strong> pendant la navigation.') + BR +
    P('Il suffit d&#39;aller dans les paramètres de l&#39;appli, puis dans « Alertes en navigation », et de cocher les alertes à garder. Les alertes décochées n&#39;apparaissent plus pendant le trajet.'))
al_img = image(by['2bc08d4a-2bf0-4217-8f0b-4513189bb359'], BLOG,
    'https://img.mailinblue.com/4222425/images/content_library/original/6afc685821e3f9596858336b.png')
al_img['id'] = nid()
al_av = avantages(by['15cf858d-8b82-4237-b876-f3b432b64c51'],
    (TR, 'Des alertes utiles sans surcharge d&#39;informations : vos conducteurs gardent l&#39;œil sur la route et ne voient que ce qui compte pour eux.'),
    (PM, 'Une communauté qui signale en temps réel ce qui se passe sur la route, au service de la sécurité de tous.'))
al_bt = bouton(by['51830496-8a70-4d60-9fc3-d58afeed3a90'], BLOG)

h_gps = copy.deepcopy(by['eebb4c3d-4fb2-461c-902f-6fad7cb778b5'])
h_gps['content'] = '<h2><span style="color: rgb(0, 0, 0); font-size: 32px;">Les nouveautés du GPS Premium</span></h2>'

new = [badge, h_appli,
       titre(t_base, 'Les amis en commun'), amis_txt, amis_img, amis_av, amis_bt,
       h_gps,
       titre(t_base, 'Un recalcul d&#39;itinéraire plus efficace'), rec_txt, rec_img, rec_av, rec_bt,
       titre(t_base, 'Voir sa destination avant d&#39;y arriver'), sv_txt, sv_img, sv_av, sv_bt,
       titre(t_base, 'Le nom de la voie toujours affiché'), rue_txt, rue_img, rue_av, rue_bt,
       titre(t_base, 'Les alertes de la communauté, au choix'), al_txt, al_img, al_av, al_bt]
row['content'][0]['content'] = new

ids = []
def walk(n):
    if isinstance(n, dict):
        if 'id' in n: ids.append(n['id'])
        for v in n.values(): walk(v)
    elif isinstance(n, list):
        for v in n: walk(v)
walk(d)
assert len(ids) == len(set(ids)), 'ids en double'
open('template_final_v3.txt', 'w').write(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10**9))
print('ok', len(new), 'blocs')

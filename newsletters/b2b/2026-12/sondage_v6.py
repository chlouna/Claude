# v6 : bloc résultats au format d'origine (question, 3 barres, 1 phrase) + teaser avec la question de janvier.
import yaml, re
d = yaml.safe_load(open('template_final_v5.txt')); old = yaml.safe_load(open('template_final_v4.txt'))
def poll(doc): 
    r = [r for r in doc['body']['content'][0]['content'] if r['id'].startswith('6d2fec2d')][0]
    return {i['id']: i for i in r['content'][0]['content']}
P, O = poll(d), poll(old)
RES = {'FR': '4ac3fe59-4ad4-456c-a27f-b2b1f893b829', 'EN': 'f9ddd4b3-436d-424b-b4a3-6198b4742012', 'ES': '6386096c-ecee-4a96-a812-2babeb1474f5',
       'IT': '2dccc62d-038f-4053-baca-935d623ef5a5', 'NL': 'fd9e5208-1ff8-4853-9b3c-98ab1f0d173e'}
TEA = {'FR': '800f6d45-4a57-4524-8d5d-0bdbaf287365', 'EN': '98673e7a-f342-4917-a17f-a2215f968806', 'ES': 'd7f8347a-4e49-4b06-b69c-28e3ed7addc0',
       'IT': 'e3f28d28-0f4b-4d10-b39f-0fe290086d51', 'NL': '9d751fbe-fe61-4be7-bf39-ac7fa45ad48b'}
C = {
'FR': ('Pour réduire le risque sur la route, quel est selon vous le levier le plus efficace&nbsp;?',
       ['Un camion bien entretenu', 'Les aides à la conduite', 'Les alertes GPS sur les zones de danger'],
       'Pour 52&nbsp;% des répondants, un camion bien entretenu passe devant toute autre mesure de sécurité, loin devant les alertes GPS (6&nbsp;%).',
       'En 2026, qu&#39;est-ce qui a le plus contribué à de bonnes conditions de travail sur la route&nbsp;?'),
'EN': ('To reduce risk on the road, what is the most effective lever in your view?',
       ['A well maintained truck', 'Driver assistance systems', 'GPS alerts on danger zones'],
       'For 52% of respondents, a well maintained truck comes before any other safety measure, far ahead of GPS alerts (6%).',
       'In 2026, what contributed most to good working conditions on the road?'),
'ES': ('Para reducir el riesgo en la carretera, ¿cuál es para ti la palanca más eficaz?',
       ['Un camión bien mantenido', 'Las ayudas a la conducción', 'Las alertas GPS en zonas de peligro'],
       'Para el 52&nbsp;% de los encuestados, un camión bien mantenido está por delante de cualquier otra medida de seguridad, muy por encima de las alertas GPS (6&nbsp;%).',
       'En 2026, ¿qué ha contribuido más a unas buenas condiciones de trabajo en la carretera?'),
'IT': ('Per ridurre il rischio su strada, qual è secondo Lei la leva più efficace?',
       ['Un camion ben manutenuto', 'I sistemi di assistenza alla guida', 'Gli avvisi GPS sulle zone di pericolo'],
       'Per il 52% degli intervistati, un camion ben manutenuto viene prima di qualsiasi altra misura di sicurezza, molto davanti agli avvisi GPS (6%).',
       'Nel 2026, cosa ha contribuito di più a buone condizioni di lavoro su strada?'),
'NL': ('Wat is volgens u de meest effectieve maatregel om het risico op de weg te verkleinen?',
       ['Een goed onderhouden vrachtwagen', 'Rijhulpsystemen', 'Gps-meldingen bij gevarenzones'],
       'Voor 52% van de respondenten gaat een goed onderhouden vrachtwagen boven elke andere veiligheidsmaatregel, ver vóór gps-meldingen (6%).',
       'Wat heeft in 2026 het meest bijgedragen aan goede arbeidsomstandigheden op de weg?')}
V = ['52', '42', '6']
for L, (q, labels, phrase, nq) in C.items():
    h = O[RES[L]]['content']
    h, n = re.subn(r'(font-size:18px;[^>]*>\s*).*?(\s*</p>)', lambda m: m.group(1) + q + m.group(2), h, flags=re.S); assert n == 1
    it = iter(labels)
    h, n = re.subn(r'(font-size:13px; color:#ffffff;">)[^<]*(</td>)', lambda m: m.group(1) + next(it) + m.group(2), h); assert n == 3
    it = iter(V)
    h, n = re.subn(r'(color:#FFFF18;">)\d+%(</td>)', lambda m: m.group(1) + next(it) + '%' + m.group(2), h); assert n == 3
    it = iter(V)
    h, n = re.subn(r'width="\d+%"( style="background-color:#FFFF18;)', lambda m: f'width="{next(it)}%"' + m.group(1), h); assert n == 3
    h, n = re.subn(r'(font-size:12px; color:#a8b4d8;">\s*).*?(\s*</p>)', lambda m: m.group(1) + phrase + m.group(2), h, flags=re.S); assert n == 1
    P[RES[L]]['content'] = h
    t = O[TEA[L]]['content']
    t, n = re.subn(r'(font-size:16px; font-weight:700; color:#FFFFFF; line-height:1.5;">\s*).*?(\s*</p>)', lambda m: m.group(1) + nq + m.group(2), t, flags=re.S); assert n == 1
    P[TEA[L]]['content'] = t
out = yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10**9); yaml.safe_load(out)
open('template_final_v6.txt', 'w').write(out); print('ok')

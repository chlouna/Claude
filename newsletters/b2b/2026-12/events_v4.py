# Retire les 3 blocs Événements (FR, EN, NL) et la ligne « Événements » des récaps, numérotation I à III.
import yaml
d=yaml.safe_load(open('template_final_v3.txt'))
rows=d['body']['content'][0]['content']
EV={'350a7f22-548d-4b88-9264-381d415e0941','3f3110c5-4ba4-4646-ae47-82371d7aec16','2f93da0d-d338-4c55-8e5c-1cadbec7a5cb'}
n=len(rows); rows[:]=[r for r in rows if r['id'] not in EV]; assert n-len(rows)==3
def rec(items):
    h=lambda t:f'<p><span style="color: rgb(0, 0, 0); font-size: 20px;"><strong>{t}</strong></span></p>'
    s=lambda t:f'<p><span style="color: rgb(0, 0, 0);">{t}</span></p>'
    return '<p><br></p>'.join(h(a)+s(b) for a,b in items)
R={'5d93ddd0-fa69-4745-b943-64477a84d8b7':rec([
  ('I. Infos Michelin Truckfly','Nos actualités, nouveautés et temps forts'),
  ('II. Infos Marché/Légal','Les évolutions et informations à connaître dans le secteur'),
  ('III. La question des Truckers','Une question, une réponse et les conseils de notre communauté')]),
 '63de4515-cb44-456f-896d-d8e4cfa5c2a4':rec([
  ('I. Michelin Truckfly News','Our news, updates and highlights'),
  ('II. Market / Legal Information','Updates and key information to know about the industry'),
  ('III. The Truckers’ Question','One question, one answer and advice from our community')]),
 '760c28eb-479e-4f54-abde-49a6f38e9e46':rec([
  ('I. Michelin Truckfly Nieuws','Ons nieuws, nieuwigheden en hoogtepunten'),
  ('II. Info Markt/Recht','Het belangrijkste nieuws uit de sector dat u moet weten'),
  ('III. De vraag van de Truckers','Eén vraag, één antwoord en advies van onze community')])}
done=0
for r in rows:
    for it in r['content'][0]['content']:
        if it['id'] in R: it['content']=R[it['id']]; done+=1
assert done==3
open('template_final_v4.txt','w').write(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=10**9))
print('ok',len(rows))

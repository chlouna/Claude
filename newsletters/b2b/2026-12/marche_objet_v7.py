# v7 : corrections Marché/Légal après vérification + objet de décembre en 5 langues.
import yaml
s = open('template_final_v6.txt').read()
REP = [
 # ADR : formation à distance non confirmée, retirée
 (', et la possibilité de former les conducteurs à distance.', '.'),
 (', y la posibilidad de formar a los conductores a distancia.', '.'),
 (', e la possibilità di formare gli autisti a distanza.', '.'),
 # R-Pass : remise limitée à la part infrastructure
 ('Une réduction d’environ 13&nbsp;% est prévue pour les poids lourds abonnés au télépéage qui font plus de 20 trajets par mois sur le réseau taxé.',
  'Une réduction d’environ 13&nbsp;% sur la part infrastructure est prévue pour les poids lourds abonnés au télépéage qui font plus de 20 trajets par mois sur le réseau taxé.'),
 ('get a discount of about 13%.', 'get a discount of about 13% on the infrastructure part of the charge.'),
 ('tendrán un descuento de alrededor del 13 %.', 'tendrán un descuento de alrededor del 13 % sobre la parte de infraestructura.'),
 ('krijgen ongeveer 13% korting.', 'krijgen ongeveer 13% korting op het infrastructuurdeel van de heffing.'),
 ('è prevista una riduzione di circa il 13%.', 'è prevista una riduzione di circa il 13% sulla quota infrastruttura.'),
 # Autriche : chiffres précisés, phrase WKÖ non vérifiée retirée
 ('According to the Austrian press, the infrastructure and CO2 components go up by 3.6%, and around 3.5% for articulated trucks.',
  'The infrastructure and CO2 components go up by 3.6%. For the most common truck (4 or 5 axles, Euro VI), the rate rises by about 3.5% to 59.27 cents per km, excluding VAT.'),
 ('The 75% discount for zero emission trucks remains in place until 2030. The Austrian Chamber of Commerce (WKÖ) has criticised the increase.',
  'The 75% discount on the infrastructure charge for zero emission trucks remains in place until the end of 2030.'),
 ('Sources: Vienna.at · Austrian Ministry of Transport', 'Sources: ORF · Der Standard · Vol.at'),
 # NL : bedragen 2027 inmiddels vastgesteld
 ('Volgens de RDW zijn de definitieve bedragen voor 2027 nog niet officieel vastgesteld. Controleer de tarieven voor uw vrachtwagens op vrachtwagenheffing.nl.',
  'De bedragen voor 2027 zijn op 30 september 2026 vastgesteld in de Staatscourant. Controleer de tarieven voor uw vrachtwagens op vrachtwagenheffing.nl.'),
 ('Bronnen: RDW · Eerste Kamer · Staatscourant', 'Bronnen: RDW · Staatscourant'),
]
for a, b in REP:
    n = s.count(a); assert n >= 1, a; s = s.replace(a, b)
d = yaml.safe_load(s)
d['subject'] = ('{% if "FR" in contact.LANG %}R-Pass, ADR 2027 et nouveautés GPS : ce qui change{% endif %} '
  '{% if ( "EN" in contact.LANG ) or ( ( contact.LANG != "FR" ) and ( contact.LANG != "ES" ) and ( contact.LANG != "NL" ) and ( contact.LANG != "IT" ) ) %}Austrian tolls, R-Pass and GPS updates for 2027{% endif %} '
  '{% if "ES" in contact.LANG %}ADR 2027, R-Pass y novedades GPS: lo que cambia{% endif %} '
  '{% if "IT" in contact.LANG %}R-Pass, ADR 2027 e novità GPS: cosa cambia{% endif %} '
  '{% if "NL" in contact.LANG %}Vrachtwagenheffing, R-Pass en gps: wat verandert{% endif %} ')
out = yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10**9); yaml.safe_load(out)
open('template_final_v7.txt', 'w').write(out); print('ok')

"""V2 sur le code de Louna : titres GPS « nouveautés qui t'ont aidé », ce mois-ci = photos de camion en grand,
conditions de langue ajoutées sur les boutons GPS (lignes sans condition)."""
import re, yaml
from pathlib import Path
D = Path(__file__).parent
src = (D / "template_user.yaml").read_text()
d = yaml.safe_load(src)
R = d["body"]["content"][0]["content"]
NB = "&nbsp;"; BLK = 'style="color: rgb(0, 0, 0);"'; BR = "<p><br></p>"
def P(t): return f"<p><span {BLK}>{t}</span></p>"
def H3(t): return f'<h3 class="default-heading3"><span style="font-style:normal;text-decoration:none;font-weight:700;color:rgb(6, 24, 102);">{t}</span></h3>'
def lang(r):
    c = r.get("condition", "")
    if '"EN"' in c: return "EN"
    for l in ("FR", "IT", "ES", "NL"):
        if f'"{l}"' in c: return l
GPS = {"FR": "Les nouveautés qui t’ont simplifié la route cette année",
       "IT": "Le novità che ti hanno semplificato la strada quest’anno",
       "ES": "Las novedades que te han facilitado la carretera este año",
       "EN": "The new features that made your year on the road easier",
       "NL": "De nieuwe functies die je dit jaar onderweg hebben geholpen"}
S1 = {"FR": ("Nouveau ce mois-ci" + NB + ": vois les photos de camion en grand",
             ["Appuie sur la <strong>photo du camion</strong> d’un conducteur" + NB + ": elle s’affiche en grand, comme la photo de profil.",
              "<strong>Pratique</strong> pour admirer un beau camion ou reconnaître celui d’un collègue croisé sur une aire" + NB + "!"]),
      "IT": ("Nuovo questo mese: guarda le foto dei camion in grande",
             ["Tocca la <strong>foto del camion</strong> di un autista: si apre in grande, come la foto profilo.",
              "<strong>Comodo</strong> per ammirare un bel camion o riconoscere quello di un collega incontrato in un’area di sosta!"]),
      "ES": ("Nuevo este mes: mira las fotos de los camiones en grande",
             ["Toca la <strong>foto del camión</strong> de un conductor: se abre en grande, como la foto de perfil.",
              "¡<strong>Práctico</strong> para admirar un buen camión o reconocer el de un compañero que te cruzaste en un área de servicio!"]),
      "EN": ("New this month: see truck photos full size",
             ["Tap a driver’s <strong>truck photo</strong>: it opens full size, just like the profile photo.",
              "<strong>Handy</strong> for admiring a great truck or recognising a colleague’s truck at a truck stop!"]),
      "NL": ("Nieuw deze maand: bekijk truckfoto’s in het groot",
             ["Tik op de <strong>truckfoto</strong> van een chauffeur: die opent in het groot, net als de profielfoto.",
              "<strong>Handig</strong> om een mooie truck te bewonderen of de truck van een collega op een parking te herkennen!"])}
n_gps = n_s1 = n_btn = 0
for i, r in enumerate(R):
    t = r.get("title", "")
    if t.startswith("GPS 2026"):
        r["content"][0]["content"][0]["content"] = H3(GPS[lang(r)]); n_gps += 1
    elif t.startswith("Photos en grand"):
        h, ps = S1[lang(r)]; it = r["content"][0]["content"]
        it[0]["content"] = H3(h); it[1]["content"] = BR.join(P(x) for x in ps); n_s1 += 1
    elif t == "Section" and not r.get("condition") and R[i - 1].get("title", "").startswith("Captures GPS"):
        r["condition"] = R[i - 1]["condition"]; r["title"] = "Bouton GPS " + lang(r); n_btn += 1
assert (n_gps, n_s1, n_btn) == (5, 5, 5), (n_gps, n_s1, n_btn)
out = yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=10**9)
img = lambda x: re.findall(r"content_library/original/[a-z0-9.]+|placeholder-images/[a-z.]+", x)
assert img(src) == img(out)
ids = re.findall(r"^\s*id: (\S+)", out, re.M); assert len(ids) == len(set(ids))
(D / "template_final.txt").write_text(out); print("ok")

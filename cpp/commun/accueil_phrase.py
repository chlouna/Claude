"""Accueil sans picto : on efface le picto du visuel fini et on pose une phrase à sa place.

    python3 commun/accueil_phrase.py nettoyer <CPP>   # avant accueil_android.py / accueil_apple.py
    python3 commun/accueil_phrase.py phrase <CPP>     # après : pose la phrase sur les 2 formats

nettoyer : efface le picto (inpainting) et, s'il chevauche le téléphone, remet la capture
           du téléphone par-dessus. Écrit assets/photos/accueil-propre-<CPP>.png.
phrase   : pose la phrase dans un encadré Michelin Blue, à l'emplacement du picto, en Google Play
           (1080 × 1920) et en App Store (1284 × 2778, même photo agrandie et recadrée).
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

CPP = Path(__file__).resolve().parent.parent
POLICE = CPP / "assets" / "fonts" / "Inter-Bold.otf"
BLEU = (6, 24, 102)

REGLAGES = {
    "restaurant": {
        "picto": (722, 620, 906, 832),
        "phrase": "Trouvez où manger sur votre route",
        "encadre": (790, 726, "picto"),  # centre x, centre y (px du visuel 1080 × 1920) ; largeur None = ajustée au texte, sur une ligne
        "decalage_apple": 220,
    },
    "parking": {
        "picto": (292, 830, 510, 1075),
        "telephone": ("carte-parkings.png", 545, 1414, 790, 6.4),
        "phrase": "Trouvez où vous garer sur votre route",
        "encadre": (790, 726, "picto"),
        "decalage_apple": 140,
    },
}


def nettoyer(nom):
    r = REGLAGES[nom]
    src = Image.open(CPP / "assets" / "photos" / f"accueil-fini-{nom}.webp").convert("RGB")
    a = np.asarray(src)
    m = np.zeros(a.shape[:2], np.uint8)
    x0, y0, x1, y1 = r["picto"]
    m[y0:y1, x0:x1] = 255
    # Comblement simple : la phrase est posée par-dessus cette zone, qui ne se voit donc plus.
    if nom == "parking":
        # la zone n'est plus cachée par la phrase : on y recopie la rangée de camions juste à gauche,
        # puis on fond les bords
        largeur = x1 - x0
        rempli = a.copy()
        rempli[y0:y1, x0:x1] = a[y0:y1, x0 - largeur : x0]
        bord = np.zeros(a.shape[:2], np.uint8)
        for (ya, yb, xa, xb) in ((y0 - 4, y1 + 4, x0 - 5, x0 + 5), (y0 - 4, y1 + 4, x1 - 5, x1 + 5), (y0 - 5, y0 + 5, x0, x1), (y1 - 5, y1 + 5, x0, x1)):
            bord[ya:yb, xa:xb] = 255
        propre = Image.fromarray(cv2.inpaint(rempli, bord, 5, cv2.INPAINT_TELEA)).convert("RGBA")
    else:
        # restaurant : le picto (et son ombre) est sur le ciel. Pour chaque ligne, on fond le ciel
        # entre la colonne juste à gauche et celle juste à droite de la zone : dégradé régulier, sans raccord.
        rempli = a.astype(float).copy()
        X0, X1, Y0, Y1 = 708, 934, 610, 812
        gauche = a[Y0:Y1, X0 - 6 : X0].mean(axis=1)
        droite = a[Y0:Y1, X1 : X1 + 6].mean(axis=1)
        w = np.linspace(0, 1, X1 - X0)[None, :, None]
        rempli[Y0:Y1, X0:X1] = gauche[:, None, :] * (1 - w) + droite[:, None, :] * w
        rempli = cv2.GaussianBlur(rempli.astype(np.uint8), (0, 0), 0.8)
        rempli[: Y0 - 2] = a[: Y0 - 2]
        rempli[Y1 + 2 :] = a[Y1 + 2 :]
        rempli[:, : X0 - 2] = a[:, : X0 - 2]
        rempli[:, X1 + 2 :] = a[:, X1 + 2 :]
        # pointe du picto et ombre sous la zone (sur le toit et les arbres) : inpainting
        z = a[Y1 - 4 : 850, X0:X1].astype(int)
        r_, g_, b_ = z[..., 0], z[..., 1], z[..., 2]
        reste = np.zeros(a.shape[:2], np.uint8)
        reste[Y1 - 4 : 850, X0:X1] = (((r_ > 200) & (g_ < 150)) | (z.min(axis=2) > 200) | ((b_ > 180) & (r_ < 120))) * 255
        reste[Y1 - 6 : Y1 + 4, X0:X1] = 255
        reste[806:838, 798:848] = 255  # ombre grise sous la pointe
        propre = Image.fromarray(cv2.inpaint(rempli, cv2.dilate(reste, np.ones((5, 5), np.uint8)), 6, cv2.INPAINT_TELEA)).convert("RGBA")
    if "telephone" in r:
        cap, cx, cy, hauteur, angle = r["telephone"]
        tel = Image.open(CPP / nom / "captures" / cap).convert("RGBA")
        tel = tel.resize((round(tel.width * hauteur / tel.height), round(hauteur)), Image.LANCZOS)
        tel = tel.rotate(-angle, resample=Image.BICUBIC, expand=True)
        propre.alpha_composite(tel, (round(cx - tel.width / 2), round(cy - tel.height / 2)))
    propre.convert("RGB").save(CPP / "assets" / "photos" / f"accueil-propre-{nom}.png")
    print(nom, ": picto effacé")


def poser(img, cx, cy, largeur, texte, echelle):
    """Encadré Michelin Blue arrondi, texte blanc centré sur plusieurs lignes."""
    taille = round(44 * echelle)
    police = ImageFont.truetype(str(POLICE), taille)
    pad = round(24 * echelle)
    d = ImageDraw.Draw(img)
    if largeur is None:
        largeur = round(d.textlength(texte, font=police) + 2 * pad + 4)
    elif largeur == "picto":
        largeur = round(520 * echelle)
    mots, lignes, ligne = texte.split(), [], ""
    for mot in mots:
        essai = (ligne + " " + mot).strip()
        if d.textlength(essai, font=police) <= largeur - 2 * pad:
            ligne = essai
        else:
            lignes.append(ligne)
            ligne = mot
    lignes.append(ligne)
    interligne = round(taille * 1.3)
    h = interligne * len(lignes) + 2 * pad - (interligne - taille)
    # Bloc collé au bord gauche (lecture en Z : accroche en haut à droite, phrase à gauche)
    cx = largeur / 2
    x0, y0 = 0, round(cy - h / 2)
    # ombre douce
    ombre = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(ombre).rounded_rectangle((x0 - 40, y0 + 8, x0 + largeur, y0 + h + 8), radius=round(18 * echelle), fill=(0, 0, 0, 90))
    img.alpha_composite(ombre.filter(ImageFilter.GaussianBlur(14 * echelle)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, y0, x0 + largeur, y0 + h), radius=round(18 * echelle), fill=BLEU + (240,), corners=(False, True, True, False))
    for i, l in enumerate(lignes):
        lw = d.textlength(l, font=police)
        d.text((cx - lw / 2, y0 + pad + i * interligne - round(taille * 0.12)), l, font=police, fill="white")


def phrase(nom):
    r = REGLAGES[nom]
    cx, cy, largeur = r["encadre"]
    gp = CPP / nom / "png" / "google-play" / f"{nom}-01-accueil.png"
    img = Image.open(gp).convert("RGBA")
    poser(img, cx, cy, largeur, r["phrase"], 1)
    img.convert("RGB").save(gp)
    s = 2778 / 1920  # la photo Apple est agrandie de ce facteur puis décalée
    ap = CPP / nom / "png" / "app-store" / f"{nom}-01-accueil.png"
    img = Image.open(ap).convert("RGBA")
    poser(img, cx * s - r["decalage_apple"], cy * s, largeur if not isinstance(largeur, (int, float)) else largeur * s, r["phrase"], s)  # centré aussi en Apple
    img.convert("RGB").save(ap)
    print(nom, ": phrase posée (Google Play et App Store)")


if __name__ == "__main__":
    {"nettoyer": nettoyer, "phrase": phrase}[sys.argv[1]](sys.argv[2])

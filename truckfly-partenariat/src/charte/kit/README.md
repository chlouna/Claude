# MICHELIN — Digital Kit · Brand Chapter 2 (charte light)

Assets de marque préparés pour un usage digital (web / app), dérivés du dossier `Brand 2.0`
(Brand Guidelines juillet 2026, document transitoire, **Confidentiel D3 — Do Not Share**).
Préparé par DIGILAB. Usage interne projets Michelin uniquement.

## Contenu

- `michelin-tokens.css` — variables CSS (couleurs 3 niveaux, échelle typo, @font-face Bib) + classes utilitaires.
- `michelin-tokens.json` — mêmes tokens au format JSON (Figma Tokens / Style Dictionary).
- `fonts/` — Bib Light & Bold en WOFF2 / WOFF (web), OTF (design tools) et TTF ; `BIB-fonts.zip` regroupe le tout. Noto Sans : Google Fonts ou système.
- `logo/` — logo commercial horizontal & vertical, en `-blue` (#061866), `-white`, `-black`, et une version `currentColor`.
- `michelin-man/` — Michelin Man « Sprinter » : Outline & Full Outline (`-blue`, `-black`), Outline reverse (`-white`, fichier
  officiel aux détails optiquement ajustés pour fond sombre), Full (`-white`, version pleine), et versions `currentColor`.
- `patterns/` — M‑pattern (small) et Mesh (one / multi) : `-white` (#F5F3F1, pour fond bleu), `-blue` (#000E38 Space Blue,
  ton sur ton sur Michelin Blue) et `currentColor`.
- `structure/` — ingredient structural officiel (PNG blanc sur transparent, 4500 px) en 4:5, 9:16 et 4:5 encoche centrée.
- `png/` — exports PNG 2000 px fond transparent du Michelin Man et des logos, pour les usages non-dev (social, présentations).

## Versions `currentColor`

Les fichiers sans suffixe de couleur utilisent `fill: currentColor` : inlinés dans le HTML (ou via `<svg><use>`),
ils prennent la couleur CSS du texte parent. Exemple :

```html
<span style="color:#061866"> …contenu de michelin-man-outline.svg… </span>
```

Couleurs autorisées pour logo et Michelin Man : Michelin Blue sur fond clair, blanc sur fond sombre, noir en N&B.
Pour le Michelin Man en blanc sur fond sombre, préférer `michelin-man-outline-reverse.svg` (fichier officiel) à une
simple recoloration.

## Normalisations appliquées (vs fichiers source)

- Logo horizontal RGB source en `#242B59` → normalisé en Michelin Blue `#061866`.
- Noirs Illustrator `#1D1D1B` / `#222323` → Velvet Black `#000000`.
- Fichier source `…VERTICAL_WHITE.svg` écarté : c'est une planche d'exécution agence, pas un logo. Le blanc vertical est
  dérivé du master RGB.
- Prologue XML retiré, `role="img"` + `aria-label` ajoutés.

## Rappels d'usage (charte)

- Logo + Michelin Man obligatoires sur chaque asset, jamais au même poids visuel. Logo mini 50 px.
- Bib : titres, **bold, casse de phrase (majuscule initiale, jamais en capitales)**. Noto Sans : corps, navigation (bold uppercase), notes.
- Highlight Yellow : touches subtiles, **sur fond bleu uniquement**.
- Blue hues ≤ 15 %, accents ≤ 5 % d'un asset. Pattern en fond uniquement, colonnes de M jamais coupées.
- Structure : fonctionnelle (cadrer, focaliser), jamais décorative, jamais deux sur un même format.

## Note

L'échelle typographique digitale (h1 → cta) est une **transposition DIGILAB** de l'ancienne charte digitale Michelin
(Michelin Unit Titling → Bib). À valider avec la Brand Team (Noémie Gonzales / Olivier Moulierac).

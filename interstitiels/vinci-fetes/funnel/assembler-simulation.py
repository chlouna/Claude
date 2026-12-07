# Assemble simulation.html à partir de simulation.tpl.html et de la page du quiz de ecrans-detail.tpl.html.
# Usage : python3 interstitiels/vinci-fetes/funnel/assembler-simulation.py
import os, re

ici = os.path.dirname(os.path.abspath(__file__))
f = open(os.path.join(ici, 'funnel.html')).read()
d = open(os.path.join(ici, 'ecrans-detail.tpl.html')).read()
css_base = f[f.index('<style>') + 7:f.index('</style>')]
css_detail = d[d.index('<style>') + 7:d.index('</style>')].replace('__CSS__', '')
css_detail = re.sub(r'body \{[^}]*\}', '', css_detail)
i = d.index('data-nom="2-quiz"')
a = d.index('<div class="page">', i)
b = d.index('</section>', i)
inner = d[a + len('<div class="page">'):b]
contenu = inner[:inner.rindex('</div>')]
contenu = contenu.replace('class="opt ok"', 'class="opt" data-ok')
contenu = contenu.replace('<div class="case">', '<div class="case" id="case">', 1)
contenu = contenu.replace('<div class="bouton">', '<div class="bouton" id="valider">', 1)
tpl = open(os.path.join(ici, 'simulation.tpl.html')).read()
open(os.path.join(ici, 'simulation.html'), 'w').write(tpl.replace('__CSS__', css_base + css_detail).replace('__CONTENU__', contenu))

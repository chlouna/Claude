"""Version 3 (16/12) : version finale validée, avec seulement 2 changements :
le panneau flèche au-dessus du fourgon est retiré, et le bloc offre + CTA est remonté au-dessus du schéma."""
import re, pathlib
ICI = pathlib.Path(__file__).parent
s = (ICI.parent / 'noel-finale-corridor-leger.html').read_text()
# 1. Retire le panneau flèche lumineuse (cadre, LED, mât) au-dessus du fourgon
s, n = re.subn(r'<rect x="26" y="2" width="68" height="64"[^>]*/>\s*(?:<circle cx="\d+" cy="\d+" r="[\d.]+" fill="(?:#5a3326|#ffb81c)"[^>]*/>\s*)+', '', s); assert n == 1, n
s, n = re.subn(r'<path d="M56 66 V74 M64 66 V74"[^>]*/>', '', s); assert n == 1, n
# 2. Remonte le bloc offre (badge, titre, texte, CTA) juste sous l'accroche ; « Plus tard » reste en bas
bas = re.search(r'<div class="bas">(.*?)</div>\s*</section>', s, re.S)
inner = bas.group(1)
tard = re.search(r'<button class="plus-tard".*?</button>', inner).group(0)
offre = inner.replace(tard, '')
# 3. L'accroche « Pour leur sécurité… » descend en bas, au-dessus de « Plus tard » (retour du 16/12)
accroche = re.search(r'<p class="accroche-haut[^>]*>.*?</p>', s, re.S).group(0)
s = s.replace(accroche, f'<div class="offre">{offre}</div>', 1)
s = s.replace(bas.group(0), f'<div class="bas">{accroche.replace("accroche-haut", "accroche-bas")}{tard}</div>\n</section>')
s = s.replace('/* ---------- Ajustements pour', '''/* Version 3 : offre et CTA remontés */
.offre { align-self: stretch; display: flex; flex-direction: column; margin-top: 14px; }
.accroche-bas { font-size: 13.5px; font-weight: 600; line-height: 1.35; color: #fff; text-align: center; margin-bottom: 4px; }
.v-plein { gap: 6px; padding-top: 58px; }
.bas { padding-top: 0; }
.guirlande-fin { height: 34px; margin-top: 2px; }
.picto-xl { max-height: 210px; }
.c-gestes-xl span { white-space: nowrap; }
@media (max-height: 760px) { .offre { margin-top: 8px; } .accroche-bas { font-size: 12.5px; } .offre .cta { margin-top: 10px; } .picto-xl { min-height: 110px; } .c-titre-xl { font-size: 14px; } .c-gestes-xl { font-size: 15px; gap: 10px; } .c-gestes-xl span + span::before { margin-right: 10px; } .corridor-xl { gap: 6px; padding-bottom: 8px; } .guirlande-fin { height: 26px; } }
/* ---------- Ajustements pour''')
# 4. Flocons gardés seulement dans l'en-tête, pour ne pas passer sur le texte
s = re.sub(r'<i style="left:\d+%;top:(1[4-9]|[2-9]\d)%[^"]*"></i>', '', s)
s = s.replace('@keyframes tombe { from { transform: translateY(-30px); } to { transform: translateY(60px)', '@keyframes tombe { from { transform: translateY(-30px); } to { transform: translateY(30px)')
s = s.replace('"interstitiel-noel-finale"', '"interstitiel-noel-v3"')
(ICI / 'noel-v3.html').write_text(s)
print(len(s.encode()) // 1024, 'Ko')

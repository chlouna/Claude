# Messages GPS : reconnexion après la coupure du 24/11

Rangés par population. Chaque dossier prioritaire contient le message in-app (`in-app.html`) et une fiche `LISEZMOI.md` : pour qui, comment les reconnaître, canaux, ordre d'envoi, textes du push et de l'e-mail.

## 1. Prioritaires

| Dossier | Pour qui | Abonnés | Canaux |
| --- | --- | --- | --- |
| `1-prioritaires/1-bloques/` | Nouveau compte créé sur le même téléphone, sans GPS | 24 | Push + in-app « Restaurer mes achats » |
| `1-prioritaires/2-invites/` | Utilisent l'app sans s'être reconnectés | 260 | In-app + e-mail (le push ne les atteint plus) |
| `1-prioritaires/3-pas-rouverts/` | Actifs avant la coupure, n'ont pas rouvert l'app depuis | 341 | Push en urgence, puis e-mail |

## 2. Autres segments (`2-autres/`)

Achat refusé (28), inactifs (366), deux abonnements (2), abonnement terminé (70), reconnectés (952), abonnement récupéré (70) : un message in-app chacun, à activer selon les décisions.

## À exclure de tous les envois

- Les licences entreprise (38) : elles passent par leur gestionnaire de flotte.
- Toute personne qui s'est reconnectée ou a retrouvé son GPS entre-temps (à recalculer juste avant chaque envoi).

## Aperçu et régénération

- `apercu.html` : les 9 messages côte à côte, les prioritaires en premier. `planche.png` : la même chose en image.
- Régénérer les in-app : `python3 scripts/generer_gps.py`.

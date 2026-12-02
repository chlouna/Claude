# 🔴 GPS pas rouverts : 341 abonnés

## C'est pour qui ?

Des abonnés GPS qui **utilisaient l'app avant la coupure** (au moins une ouverture dans les 30 jours précédents), mais qui **ne l'ont pas rouverte depuis le 24/11**. Ils paient toujours leur abonnement.

**Comment les reconnaître :** abonnement GPS actif, actifs dans les 30 jours avant le 24/11, aucune ouverture de l'app depuis.

## Pourquoi c'est urgent

Ils sont **encore joignables par push, mais seulement jusqu'à leur prochaine ouverture de l'app** : ensuite ils passent en invités et le push ne les atteint plus. Il faut envoyer le push tout de suite, en commençant par les renouvellements à moins de 7 jours.

## Ce qu'ils doivent faire

Rouvrir l'app et se **reconnecter**.

## Canaux, dans l'ordre

| Quand | Canal | Message |
| --- | --- | --- |
| J0, aujourd'hui | Push | ci-dessous |
| J+2, s'ils ne se sont pas reconnectés | E-mail | ci-dessous |
| J+3 | Push de rappel | ci-dessous |
| À leur réouverture de l'app | In-app | `in-app.html` |

### Push
- **Titre :** N'oublie pas de te reconnecter ! 👋
- **Texte :** Ton abonnement t'attend : parkings, douches, restos et GPS poids lourd. Reconnecte-toi en 2 secondes !
- **Lien :** écran de connexion

### Push de rappel (J+3)
- **Titre :** Prochaine pause, bon plan ⭐
- **Texte :** Retrouve tes favoris et ton GPS poids lourd : reconnecte-toi en un clic.

### E-mail
Même texte que l'e-mail des invités (`../2-invites/LISEZMOI.md`), avec un autre objet :
- **Objet :** Ton abonnement Michelin Truckfly est prêt pour ta prochaine route 🚛
- **Aperçu :** Reconnecte-toi : parkings, avis et GPS t'attendent.

### In-app
`in-app.html` · « Te revoilà ! N'oublie pas de te reconnecter » · s'affiche quand ils rouvrent l'app sans se reconnecter.

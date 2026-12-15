# Interstitiel Michelin Truckfly × VINCI Autoroutes · Fêtes de fin d'année

**Offre** : 2 mois de GPS offerts aux **1000 premiers** qui répondent au quiz sécurité.
**Thème** : nos anges gardiens (les patrouilleurs en jaune, un homme et une femme) veillent sur la route pendant les fêtes.
**Budget** : opération cofinancée. Michelin Truckfly 6 922 €, VINCI Autoroutes 4 710 €.
**Couleurs** : charte Michelin Truckfly (bleu, jaune) + rouge VINCI Autoroutes `#E20025` (bandeau du haut, badge, écharpes des anges, guirlande, bande du fourgon). Logo officiel : `assets/vinci-autoroutes.png`.

## Parcours écran par écran (demande de Lola, 07/12)

3 écrans, comme dans le vrai formulaire : l'interstitiel, la page du quiz (les 3 questions sur une seule page, capture en hauteur) et l'écran de fin (activation le 1er janvier). La page du quiz reprend le rendu en ligne (réponses en petits boutons, champ téléphone, bouton avec flèche). Vidéo de simulation (23 s) : `funnel/Truckfly-VINCI-simulation-parcours.mp4` (10 captures des étapes clés dans `funnel/video-captures/`), régénérer avec `python3 interstitiels/vinci-fetes/funnel/assembler-simulation.py` puis `node interstitiels/vinci-fetes/funnel/video.mjs`. Fichiers : `funnel/detail/` (un PNG par écran, `planche-parcours.png`, `Truckfly-VINCI-parcours-ecran-par-ecran.pdf`). Régénérer : `node interstitiels/vinci-fetes/funnel/ecrans-detail.mjs`.

## Version finale (retours VINCI du 01/12)

- Visuel : le schéma du corridor de sécurité en grand, au centre ; plus de personnages ni de fourgon (`png/vfin-finale-corridor.png`, code OneSignal `onesignal/noel-finale-corridor.html`, et sa version allégée à copier-coller `onesignal/noel-finale-corridor-leger.html`, 35 Ko au lieu de 128 Ko, même rendu).
- Accroche : « Pour leur sécurité et la tienne, protège les équipes de patrouille. » (sans « pendant les fêtes » : la vigilance vaut toute l'année).
- Titre : « Pour les fêtes, 2 mois de GPS offerts ». Texte : « Respecter le corridor de sécurité, c'est le plus beau cadeau à faire aux patrouilleuses et patrouilleurs. Réponds à 3 questions : les 1 000 premiers gagnent 2 mois de GPS. » Bouton : « Je participe au quiz ».

## Retours du rendez-vous VINCI (18/11)

- **Choix 1** retenu (proposition A). Deux versions : avec ailes et auréoles, ou patrouilleurs sans ailes ni auréole (`va2`, « A bis »).
- Pas de « gilet jaune » ni d'« anges gardiens » dans les textes (le gilet reste dans le visuel). Formulations non genrées : « celles et ceux qui veillent sur la route », « les équipes d'intervention ». 4 propositions d'accroche dans le PDF.
- Nouveau logo VINCI Autoroutes blanc : fichier officiel reçu, détouré sur fond transparent (`assets/vinci-autoroutes-blanc.png`).
- Pas d'email ni de téléphone dans le quiz : le compte est reconnu par l'identifiant trucker (`user_id`). Une participation par compte. À voir côté tech : que le lien Tally reçoive directement l'ID du trucker.
- Écran de fin : « On a bien reçu ta participation ! », avec « profite de tes 2 mois de GPS dès le [date à confirmer] ».
- Parcours en 4 écrans pour VINCI : `funnel/` (`parcours.png` et un PNG par écran ; régénérer avec `node interstitiels/vinci-fetes/funnel/capturer.mjs`).

**Rétroplanning** : vendredi 20/11 envoi de la proposition à VINCI · d'ici le 27/11 retour VINCI (validation ou modifications) · facturation · programmation de l'interstitiel du 10 au 15 décembre.

**Mise en forme du Tally (20/11)** : réponses choisies et case cochée en bleu Michelin (le rouge faisait « mauvaise réponse »), touches de rouge VINCI : ligne en haut, trait sous le titre, liseré du « Le saviez-vous ? », intertitres de l'écran de fin. Les touches CSS ne s'appliquent au formulaire publié qu'avec Tally Pro.

## Parcours

1. L'interstitiel s'affiche dans l'app (bouton vers le quiz, « Plus tard » ou la croix pour fermer).
2. Au clic, le conducteur arrive sur une autre page, le formulaire Tally : 3 questions sécurité, puis email + téléphone + consentement.
3. On récupère les emails et téléphones pour activer les 2 mois.
4. Le formulaire se ferme seul à 1000 réponses (une seule réponse par email).

Lien d'édition Tally (brouillon, pas encore publié) : https://tally.so/forms/q5L7Y2/edit

Le lien du quiz reçoit `?user_id=…&source=interstitiel-noel-a|a-bis|b|c|d` (champs cachés du formulaire). Le quiz tient sur une seule page, sans saisie d'email ni de téléphone.

Mise en forme du formulaire : couleurs (fond blanc, texte bleu, bouton jaune), police Inter, boutons « Continuer » puis « Je valide ma participation », téléphone en +33 par défaut. La forme des boutons et des champs (mise en forme avancée) ne s'applique au formulaire publié qu'avec Tally Pro.

Boutons (un par proposition) : A « Je veux mes 2 mois de GPS offerts », B « Je veux gagner 2 mois de GPS », C « Je déballe mes 2 mois de GPS », D « Je veux mes 2 mois de GPS gratuits », avec « Plus tard » en dessous.

## Fichiers

- `index.html` : les 4 propositions au format téléphone (390 × 844), avec de petites animations.
- `png/` : un PNG par proposition en 1170 × 2532, plus `planche.png`.
- Régénérer les PNG : `node interstitiels/vinci-fetes/capturer.mjs`.
- `onesignal/` : le code HTML de l'in-app message OneSignal de chaque proposition (`noel-a-anges-gardiens.html`, `noel-a-bis-patrouilleurs.html`, `noel-b-gilet-jaune.html`, `noel-c-cadeau.html`, `noel-d-pere-noel.html`), avec dessins, logos et police intégrés. Régénérer après une modif de `index.html` : `python3 interstitiels/vinci-fetes/onesignal/generer.py`.
- `presentation/` : la proposition à envoyer à VINCI (`Truckfly-VINCI-operation-fetes.pdf`, 9 pages). Régénérer : `node interstitiels/vinci-fetes/presentation/exporter.mjs`.

| # | Proposition | Titre | CTA |
|---|---|---|---|
| A | Pleine page : les deux anges gardiens au bord de l'autoroute, fourgon de patrouille | Ils veillent sur toi, on t'offre 2 mois de GPS | Je veux mes 2 mois de GPS offerts |
| B | Visuel + feuille blanche, étiquette « 2 mois » | Cette année, le Père Noël porte un gilet jaune | Je veux gagner 2 mois de GPS |
| C | Un cadeau avant l'heure : sapin décoré d'anges en gilet jaune (un en haut du sapin), gros cadeau blanc et rouge sous le sapin avec l'étiquette « 2 mois de GPS offerts » | Sous le sapin, 2 mois de GPS offerts | Je déballe mes 2 mois de GPS |
| D | Pleine page : le Père Noël (manches rouges) et ses deux lutins, tous en gilet jaune de patrouilleur, au bord de l'autoroute | Le Père Noël et ses lutins t'offrent 2 mois de GPS | Je veux mes 2 mois de GPS gratuits |

## Brief VINCI Autoroutes (Lola, d'après le dépliant « Corridor de sécurité »)

- **Accroche** demandée : « Pour leur sécurité et la vôtre, préservez la sécurité de vos anges gardiens pendant les fêtes de fin d'année. »
  Version utilisée (tutoiement de l'app, sans la répétition de « sécurité ») : « Pour leur sécurité et la tienne, protège tes anges gardiens pendant les fêtes de fin d'année. »
- **Pictogrammes + message** en haut de chaque interstitiel, avec les personnages : « À l'approche d'un véhicule d'intervention : JE RALENTIS / JE CHANGE DE VOIE ». Le schéma (voies, flèche du panneau en pointillés, fourgon, voiture qui change de voie) reproduit le modèle du dépliant ; à remplacer par le fichier officiel si VINCI le fournit.
- **Ordre en haut de l'écran** : logos, accroche VINCI, puis le schéma avec « À l'approche d'un véhicule d'intervention : JE RALENTIS / JE CHANGE DE VOIE », puis les personnages. En bas : badge, titre, texte de l'offre, bouton.
- **Amende de 135 €** : question 2 du quiz.
- **Règles de sécurité sur autoroute** : rappelées sur la page de remerciement du formulaire.

## Quiz (3 questions)

1. **Un véhicule d'intervention est arrêté sur la bande d'arrêt d'urgence, gyrophares allumés. Que fais-tu ?**
   - Je garde ma voie et ma vitesse
   - ✅ Je ralentis et je change de voie, ou je m'écarte le plus possible
   - Je klaxonne pour signaler ma présence
2. **Que risques-tu si tu ne respectes pas le corridor de sécurité ?**
   - Rien, c'est une simple recommandation
   - ✅ Une amende de 135 € (depuis septembre 2018, article R412-11-1 du code de la route)
   - Un simple avertissement
3. **Ton camion tombe en panne sur l'autoroute. Quel est le bon réflexe ?**
   - Je reste dans ma cabine, ceinture attachée, en attendant les secours
   - ✅ Feux de détresse, gilet enfilé, je sors et je me mets derrière la glissière
   - Je pose mon triangle de pré-signalisation derrière le camion

**Le saviez-vous ?** (repris du dépliant)
- Après la question 1 : 67 % des conducteurs français n'appliquent pas systématiquement la règle du corridor de sécurité (Baromètre de la conduite responsable, Ipsos pour la Fondation VINCI Autoroutes, 2024).
- Sur la page email : un balisage est une zone d'intervention interdite d'accès ; des aires sont accessibles tous les 15 km environ.

La page de remerciement donne les bonnes réponses et rappelle les règles de sécurité sur autoroute du dépliant : en cas de panne ou d'accident (feux de détresse, bande d'arrêt d'urgence ou refuge, gilet, évacuer, derrière la glissière, borne orange, 112, pas de triangle) et si l'on est témoin d'un accident (rouler jusqu'à la borne d'appel d'urgence).

## À compléter avant diffusion

- Validation du visuel et du logo par VINCI Autoroutes.
- Date de fin de l'offre si VINCI en veut une en plus de la limite des 1000 premiers.
- Mentions légales du jeu (règlement, RGPD) : une mention courte est en place sous le consentement, le règlement et la politique de confidentialité restent à ajouter.
- Publier le formulaire Tally (le code OneSignal pointe déjà vers https://tally.so/r/q5L7Y2).

## Relance du 15/12 : versions 2 de l'interstitiel

14 réponses au 15/12 et un objectif de 800 : on refait l'interstitiel pour le tester.
- Le bouton « Je participe » est remonté juste sous le titre.
- La fausse question « Je ralentis · Je change de voie », qui avait l'air cliquable, est retirée.
- Le visuel est allégé : plus de guirlande ni de flocons, et un tap sur le schéma ouvre aussi le quiz.
- Deux versions à tester l'une contre l'autre :
  - Version A, `onesignal/v2/noel-v2a.html` : le bouton en haut, le schéma en dessous ;
  - Version B, `onesignal/v2/noel-v2b.html` : une carte compacte.
- Côté Tally, les sources sont `interstitiel-noel-v2a` et `interstitiel-noel-v2b`.
- Planche : `onesignal/v2/planche-versions-2.png`. Générateur : `onesignal/v2/generer-v2.py`.
- Propositions de push qui ouvrent directement le quiz : `onesignal/v2/push-proposition.md`.

## Version 3 (16/12) : la version retenue

C'est la version finale validée, avec quelques changements :
- le panneau flèche au-dessus du fourgon est retiré ;
- le bloc offre et le bouton « Je participe au quiz » passent au-dessus du schéma ;
- l'accroche « Pour leur sécurité et la tienne… » descend en bas, centrée entre « JE RALENTIS · JE CHANGE DE VOIE » et « Plus tard » : on lit d'abord « Réservé aux 1 000 premiers » et l'offre ;
- les flocons qui passaient sur le texte sont retirés.

Fichiers :
- code OneSignal : `onesignal/v3/noel-v3.html` (32 Ko) ;
- aperçu : `onesignal/v3/apercu-v3.png` ;
- générateur : `onesignal/v3/generer-v3.py`.

Côté Tally, la source est `interstitiel-noel-v3`.

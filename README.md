# Le livre du Challenge 100 jours — Relance de l’automne

Collection LN-IA préparée le 21 décembre 2026 à partir des dossiers locaux.

## Lire

Ouvrir **dist/index.html** dans un navigateur. La lecture et les images fonctionnent sans serveur ; les polices web disposent de polices de remplacement hors connexion.

L’entrée **OUVRIR-LE-LIVRE.html** donne accès au lecteur, au livre intégral et au site publié. **dist/livre-integral.html** rassemble les 35 pages pour une lecture continue, sans JavaScript, et propose une mise en page d’impression via le navigateur.

- Sommaire des 7 modules.
- 35 pages : une ouverture de module puis ses quatre séances.
- Commentaire pédagogique et production attendue pour chaque affiche.
- Navigation précédente/suivante, sélection directe, galerie, agrandissement et reprise locale de lecture.
- Liens directs vers une page : `index.html#S26`.

## Dossiers

| Dossier | Contenu |
|---|---|
| `affiches/01-modules` | 7 affiches originales collectées |
| `affiches/02-seances` | 28 affiches originales collectées |
| `catalogue` | Catalogue JSON, provenance CSV et livre source Markdown |
| `dist` | Mini-site autonome et versions web des affiches |
| `verification` | Planche de contrôle et compte rendu |

Les sources ne sont ni déplacées ni modifiées. Les copies originales conservent leurs octets ; leur empreinte SHA-256 figure dans le catalogue. Les images web sont des copies optimisées. Le catalogue conserve les chemins relatifs d’origine pour permettre un audit.

## Choix éditoriaux

Les versions d’automne sont privilégiées. Le module 4 suit son parcours actualisé : du guide au message, trois variantes, vérification d’une règle, notebook et message corrigé. Les commentaires sont des synthèses de présentation, pas une transcription exacte du texte des images. Les dates ou autres mentions historiques incorporées aux affiches sont conservées. Aucune réalisation de séance ou validation personnelle n’est déduite de ces supports.

Références pédagogiques consultées : `programme-100-jours.md`, `seances.md`, `PROMPTS-modules-V1/modules.md`, les fiches des modules S17–S28 et les README des ateliers actualisés S12 et S16.

## Reconstruire la collection

Depuis ce dossier, avec Python et Pillow :

```powershell
python -m pip install -r requirements.txt
python construire.py
python verifier.py
```

Le constructeur attend les dossiers sources dans le dossier parent. Le site livré fonctionne indépendamment de ces dossiers. La reconstruction actualise le catalogue et les images, sans modifier les fichiers HTML/CSS/JS du lecteur.

Dans cette copie, les originaux `affiches/` et les dossiers sources externes ne sont pas inclus. Pour vérifier le site livré, exécuter `python verifier.py`. Pour régénérer les textes et exports web à partir du catalogue fourni, exécuter `python edition.py`, puis `python verifier.py`.

Pour un aperçu HTTP facultatif : `python -m http.server 5188 --directory dist`.

## Dépôt et publication

Ce dossier est isolé des ateliers. Le dépôt du Site reçoit le code, les 35 affiches optimisées pour le web et le catalogue. Les copies originales et la planche de contrôle restent dans la collection locale et son archive ZIP ; elles sont exclues du dépôt distant pour limiter le transfert. `dist/` est la racine de publication. La configuration Sites est conservée dans `.openai/hosting.json`. Aucun compte, service IA ou clé API n’est nécessaire au lecteur.

Le dépôt Git local utilise la branche `main`. Le dossier `dist/` est versionné pour conserver un site directement consultable. Les environnements Python, secrets locaux, copies originales et archives ZIP sont exclus par `.gitignore`. La configuration `.openai/hosting.json` n’est pas présente dans cette copie ; le distant GitHub est configuré après son initialisation locale.

## Édition web revue du 21 décembre 2026

Le catalogue historique dans catalogue/ reste la référence pour les 35 sources initiales. Le fichier edition.py applique la nouvelle ouverture du Module 01 et ses textes au catalogue web. La première affiche de Mme Valérie et ses métadonnées sont conservées dans le champ archive de M01. Les deux illustrations de la nouvelle édition ont été réalisées avec l’assistance d’une IA pour LN-IA.

- Exécuter python edition.py pour reconstituer le catalogue web à partir des fichiers du dépôt. Le constructeur historique appelle aussi cette étape.
- Lien direct vers le Module 01 : #M01. Les liens #S01 à #S28 restent valides.
- Le carnet utilise le stockage local du navigateur. L’export Markdown porte sur un chapitre ou l’ensemble du carnet. Les pièces de preuve doivent être conservées séparément.
- Le navigateur reprend la dernière page ouverte avec la clé de l’ancienne édition. L’index du livre reste accessible depuis le sommaire.
- `verifier.py` contrôle la collection originale lorsqu’elle est présente, l’édition web, les 28 affiches de séance et la cohérence du livre intégral. Le catalogue `catalogue/edition-web.json` et le livre `catalogue/livre-challenge-100jours-edition-web.md` reprennent les textes effectifs du site. Les fichiers historiques restent conservés séparément.

## Relecture et améliorations

- Reprise du dépôt distant enrichi : couverture, palette bleu et or, carnet et affiche de synthèse M01 conservés.
- Galerie séparant les 28 séances, les 7 modules et toute la collection ; recherche et filtre par module combinables.
- Notes éditoriales sur les supports historiques du module 5 et précision du caractère facultatif de l’approfondissement PWA.
- Exemple de Nadia explicitement présenté comme fictif sur la page S02.
- Livre intégral HTML imprimable et export Markdown synchronisés avec les 35 pages de l’édition web.
- Navigation au clavier qui respecte les liens et boutons actifs.
- Origine des affiches et distinction entre synthèse de présentation et texte imprimé précisées.

La recette visuelle bureau/mobile n’a pas pu être menée : l’accès aux éléments du navigateur Windows a expiré. Les contrôles de fichiers et les essais de logique du lecteur sont consignés dans `verification/`.

## GitHub et GitHub Pages

Le distant `origin` pointe vers [elhisse-CLPrepas/livre-challenge-100JOURS](https://github.com/elhisse-CLPrepas/livre-challenge-100JOURS).

Adresse du livre : [elhisse-clprepas.github.io/livre-challenge-100JOURS/](https://elhisse-clprepas.github.io/livre-challenge-100JOURS/).

Le workflow `.github/workflows/pages.yml` vérifie le livre puis publie uniquement `dist/` à chaque envoi sur `main`. Il peut aussi être lancé manuellement depuis l’onglet **Actions**. Dans **Settings → Pages**, la source de publication est **GitHub Actions**. Les ressources utilisent des chemins relatifs compatibles avec le sous-dossier du projet.

Pour publier une mise à jour après un commit local :

```powershell
git push origin main
```

Les notes du carnet restent propres au navigateur et à l’adresse du site : un carnet enregistré sur une autre adresse doit être exporté séparément.

## Ateliers cliquables et navigation Vite — 28 décembre 2026

Le livre propose désormais un accès contextualisé aux ateliers : boutons dorés en relief 3D avec reflet unique au survol ou au focus, compléments associés à chaque séance, et répertoire filtrable accessible par `#ateliers`. Les liens externes s’ouvrent dans un nouvel onglet pour conserver la place de lecture et le carnet. Les animations sont désactivées avec `prefers-reduced-motion`.

L’inventaire distingue 26 ateliers confirmés, 6 compléments et l’atelier principal S27 non confirmé. La démonstration S27 dispose de son propre accès. Le livre n’attribue pas de lien de finale d’automne S28 sans confirmation.

### Travailler avec Vite

Avec Node.js 22.12+ ou 24, et Python avec Pillow :

```powershell
npm.cmd ci
npm.cmd run dev
```

Le serveur Vite utilise `http://127.0.0.1:5188/`. Les sources du lecteur et des styles sont dans `src/`. La commande de développement reconstruit ces sources et recharge les fichiers servis. Le lecteur HTML et les ressources portables restent dans `dist/`.

```powershell
npm.cmd run build
npm.cmd run check
npm.cmd test
npm.cmd run preview
```

Vite produit un script classique IIFE et un CSS autonome pour conserver l’ouverture locale par double-clic, les chemins relatifs et la compatibilité GitHub Pages / Sites. Le carnet conserve sa clé de stockage existante.

### Mettre à jour les liens

`integrer-liens.py` lit `../liste-url-gh-pages-seances.md` lorsqu’il est disponible et génère `catalogue/ateliers.json`, `dist/ateliers.json` et `dist/ateliers.js`. Dans un clone autonome, il réutilise le catalogue versionné. Les adresses non confirmées ne deviennent pas des boutons actifs. `edition.py` synchronise aussi les liens du livre intégral et de l’export Markdown.

Le workflow GitHub Pages installe les dépendances, construit avec Vite, exécute les contrôles et publie `dist/`. Les originaux et les autres ateliers ne sont pas modifiés.

Contrôles réalisés : construction Vite, intégrité des 35 affiches, correspondance de chaque accès avec sa séance, recherche et filtres, carnet, navigation et export intégral. L’aperçu HTTP répond 200. Le contrôle visuel des effets n’a pas pu être mené : l’assistant navigateur est introuvable dans cette session.

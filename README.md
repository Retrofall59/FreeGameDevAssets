# Free Game Dev Assets

Catalogue indépendant de ressources de développement de jeux vidéo dont les conditions d'utilisation commerciale sont documentées.

## Contenu

- **37 fiches sélectionnées manuellement** dans `catalog.json`, complétées automatiquement par l'import des métadonnées de Poly Haven (modèles, textures et HDRI) à chaque déploiement et lors de la revue hebdomadaire. Flux CSV généré en parallèle.
- Site statique filtrable : recherche, catégorie, licence, moteur, format, usage commercial et attribution.
- Fiches détaillées avec liens vers la page officielle et la licence.
- Collections de départ : platformer 2D, top-down/pixel, jeu 3D.
- Export JSON/CSV et génération d'un fichier `CREDITS.md`.
- Formulaire GitHub pour proposer de nouvelles ressources.
- Surveillance hebdomadaire des pages sources : les changements et erreurs d'accès sont envoyés dans une file de revue. Aucun changement de page ne valide ou invalide automatiquement une licence.

## Licence et prudence

Les packs Quaternius référencés affichent CC0 sur leurs pages individuelles et indiquent explicitement l'usage personnel et commercial. Les packs Kenney référencés affichent CC0 ; la politique officielle Kenney confirme l'usage commercial et l'absence d'obligation d'attribution : https://kenney.nl/support.

Toujours conserver une copie du fichier de licence livré avec l'archive téléchargée et vérifier la page exacte avant publication. « Gratuit » n'est pas une licence. Les résumés du catalogue ne sont pas un avis juridique.

Aucun asset tiers n'est hébergé, mirrorré ou redistribué dans ce dépôt. Les téléchargements se font chez les éditeurs.

## Publication GitHub Pages

Le workflow `.github/workflows/pages.yml` publie le site sur GitHub Pages à chaque push sur `main`. Dans **Settings → Pages**, sélectionner **GitHub Actions** comme source de déploiement si ce n'est pas déjà fait.

URL prévue : https://retrofall59.github.io/FreeGameDevAssets/

## Vérification automatique

Le workflow `.github/workflows/pages.yml` importe automatiquement les métadonnées de tous les modèles, textures et HDRI Poly Haven via son API officielle, sans télécharger les fichiers d'assets. Le workflow hebdomadaire `.github/workflows/recheck.yml` actualise le catalogue, vérifie les pages de ressources et de licences, stocke des empreintes SHA-256 et ajoute les changements à `data/review-queue.json`. Il ne lit pas les archives téléchargées et n'interprète pas les clauses juridiques : toute alerte nécessite une revue humaine.

## Contribution

Ouvrir une issue avec le formulaire « Proposer une ressource ». Une proposition doit fournir la page exacte du pack et une preuve écrite de la licence. Une simple mention « gratuit » ne suffit pas.

## Licence du dépôt

Le code et les métadonnées originales du catalogue sont dédiés au domaine public sous CC0-1.0. Les ressources tierces restent soumises aux licences de leurs auteurs.

# IEEE ENET'Com SB : tableau de bord du stand TSYP 14

Tableau de bord interactif de l'IEEE ENET'Com Student Branch et de ses unités, pensé pour le stand d'exposition TSYP 14 et complémentaire au poster `pipeline/poster.png`.

## Ouvrir la page

`index.html` est autonome : données, photos et logos sont intégrés. Double-cliquez dessus pour l'ouvrir dans un navigateur, sans serveur. Seules les polices Google (Unbounded, Inter) passent par Internet ; hors ligne, une police système les remplace.

Pour le stand, ouvrez-la en plein écran (`Cmd + Ctrl + F` dans Chrome sur Mac). Après 90 secondes sans interaction, un diaporama de photos et de chiffres tirés du registre démarre ; un toucher le ferme et remet tous les filtres à zéro pour le visiteur suivant.

## Contenu de la page

Une seule page de type tableau de bord BI, calculée à partir des 105 événements du registre. Le poster donne les totaux ; le tableau de bord montre quand, avec qui, où et pour combien de personnes.

- **Barre de filtres** (unité, type, format) : elle s'applique à tous les graphiques, chiffres et tableaux. Toucher une barre, une case ou une ligne ajoute aussi un filtre ; « Reset all » efface tout.
- **Indicateurs** : nombre d'événements, part des événements communs à plusieurs unités, part en ligne, unité la plus active, nombre de lieux, personnes comptées.
- **Graphiques** : événements par mois (glisser sur les mois pour filtrer une période), lieux, unité × type, collaborations entre unités, plus grosses audiences, partenaires, prix.
- **Tableaux** : fiche de score des unités (triable), projets, liste des événements avec recherche.
- **Fiches détaillées** : un panneau latéral s'ouvre pour une unité (équipe, actions phares, projets, prix, partenaires), un événement (lien vTools) ou un projet. On le ferme en le faisant glisser vers la droite. `#unit-cs`, `#unit-wie`… ouvrent directement la fiche d'une unité.
- Chaque graphique a un bouton **Table** qui affiche les mêmes chiffres en tableau.

L'ancienne version « site web » (pages Accueil, Unités, Événements, Projets, Prix, Partenaires) est conservée dans `pipeline/template_site_v1.html`. Pour y revenir, copiez-la sur `template.html` puis lancez `python build.py`.

## Structure du dossier

```
IEEE-ENETCom-Booth-Dashboard/
├── index.html            page finale (générée par pipeline/build.py)
├── requirements.txt      dépendances Python
├── setup_env.sh          crée l'environnement virtuel .venv
└── pipeline/
    ├── template.html     code de la page (HTML, CSS, JS) avec deux marqueurs /*DATA*/ et /*ASSETS*/
    ├── sb.xlsx           registre SB_Activities_2026 exporté du Drive SB
    ├── poster.png        poster de la Branch (source des logos et visuels découpés)
    ├── raw_*.jpg         photos d'événements issues du dossier Drive "VR"
    ├── img/              découpes du poster (logos d'unités, visuels des projets, photos des temps forts)
    ├── run_all.sh        enchaîne toutes les étapes ci-dessous
    └── *.py              étapes du pipeline
```

## Mise en place de l'environnement

```bash
cd ~/IEEE-ENETCom-Booth-Dashboard
./setup_env.sh
source .venv/bin/activate
```

Le script crée un environnement virtuel Python, installe Pillow, openpyxl et Playwright, puis télécharge Chromium pour Playwright (utilisé seulement par `check.py`).

## Reconstruire la page

```bash
cd pipeline
./run_all.sh
```

Le pipeline s'exécute dans cet ordre :

1. `extract_register.py` lit chaque onglet d'unité de `sb.xlsx` (CASS, EMBS, IAS, IES-PES, CS, RAS, WIE) et fusionne les événements organisés en commun grâce à leur identifiant vTools. Résultat : `events.json`.
2. `vt.py` contient les dates et lieux récupérés sur les pages IEEE vTools de chaque événement. Résultat : `vtools.json`.
3. `build_data.py` écarte les réunions administratives, harmonise les catégories, ajoute dates, lieux et nombres de participants (rapport SAC), puis marque les événements de la Branch entière. Résultat : `ev_clean.json`.
4. `data2.py` définit les unités (couleurs, effectifs du poster, équipe, actions phares), les projets, les prix et les partenaires. Résultat : `data.json`.
5. `fixnames.py` corrige la casse et la ponctuation de quelques noms d'événements.
6. `crop.py` découpe dans `poster.png` les logos, les visuels des projets et les photos des temps forts, et les enregistre dans `img/`.
7. `assets.py` redimensionne et compresse les images, puis les encode en base64. Résultat : `assets.json`.
8. `build.py` injecte `data.json` et `assets.json` dans `template.html` et écrit `../index.html`.

Pour vérifier le résultat, lancez `python check.py` : il ouvre la page dans Chromium, enregistre des captures dans `pipeline/screenshots/` et affiche les éventuelles erreurs JavaScript.

## Modifier le contenu

- **Ajouter ou corriger un événement** : mettez à jour `sb.xlsx` (nouvel export du Drive), ajoutez sa date dans `vt.py`, puis lancez `./run_all.sh`.
- **Ajouter le 8ᵉ projet** : ajoutez une entrée à la liste `projects` de `data2.py` (champs `name`, `unit`, `img`, `tag`, `desc`, `team`, `tech`, `status`).
- **Changer un chiffre** : tous les chiffres sont calculés à partir de `data.json` ; corrigez la source (registre, `vt.py` ou `data2.py`) puis relancez le pipeline.
- **Regrouper les lieux autrement** : fonction `placeOf` dans `template.html`.
- **Changer le design** : les couleurs sont définies en haut de `template.html` (`--navy`, `--blue`, `--orange`) ; la couleur de chaque unité est dans `data2.py`.

## Sources des données

- Registre `SB_Activities_2026` (Drive SB, dossier Secretaria) : événements, prix, partenaires.
- Pages IEEE vTools des événements : dates et lieux.
- Dossier de candidature *IEEE ENET'Com SB 2026 Outstanding Student Branch Award* et brouillon du rapport SAC : projets, équipes, nombres de participants.
- Poster de la Branch : chiffres de l'accueil, logos et visuels.

## Points à vérifier

- Répartition par type : le poster indique 46 / 37 / 9 / 5 / 3, alors que les 105 événements du registre donnent 63 / 20 / 11 / 7 / 4. Le tableau de bord compte le registre ; une note en bas de page le précise.
- IEEEXtreme 20.0 : 110 sur le poster, 223 participants en 88 équipes dans la candidature au prix.
- CSTAM 3.0 : 581 sur le poster, 524 dans le rapport SAC (la page affiche 581).
- 8 projets sur le poster, 7 documentés (le 2ᵉ projet WIE est vide dans le rapport SAC).

# Pot SmartPot — conception mécanique

Modèle fourni par Maxime, conçu dans Shapr3D. Les fichiers sont conservés dans `Pot_fleur/`.

- [Pot_fleur.3mf](Pot_fleur/Pot_fleur.3mf) : export original fourni, unité millimètre, un objet maillé.
- [Pot_fleur.stl](Pot_fleur/Pot_fleur.stl) : export dérivé pour afficher le maillage, notamment sur GitHub. Il reprend les 657 sommets et 1310 triangles du 3MF, sans changement d'échelle.
- [Vue intérieure](Pot_fleur/pot-fleur-vue.png).
- [Vue latérale](Pot_fleur/pot-fleur-vue2.png).

![Vue intérieure du pot](Pot_fleur/pot-fleur-vue.png)

![Vue latérale du pot](Pot_fleur/pot-fleur-vue2.png)

Le fichier natif `.shapr` n'est pas fourni ; les formats 3MF et STL sont des maillages, pas l'historique de conception paramétrique. La géométrie est publiée comme conception mécanique du pot. L'impression, l'étanchéité, le logement de la carte et les effets du matériau sur l'antenne restent à vérifier avant fabrication.

## V5 à importer dans le pot

Utiliser le [STEP assemblé V5 GEO010](../pot_fleur_v5_provisoire/exports_3D/SmartPot_V5_assemblee.step), avec [vue du dessous](../pot_fleur_v5_provisoire/exports_3D/V5_dessous.png). Vérifier le dégagement de R10/R11 au dos et les deux fixations. La proposition de placement a été reprise dans Shapr3D le 6 décembre 2026 ; voir [Assemblage V5](Assemblage_V5/README.md). Le montage mécanique reste à valider.

Les anciens modèles de carte et assemblages sont conservés dans [old/Mecanique](../old/Mecanique/).

## Reprise native du 6 décembre 2026

Le projet original `Pot_fleur` a été dupliqué en **Pot_fleur_V5_GEO010** dans Shapr3D. Le STEP V5 actuel y a été intégré sous le pot ; les anciennes cartes restent masquées. Le pot lui-même est conservé sans changement de forme.

![Placement V5 sous le pot](Assemblage_V5/Pot_V5_oblique.png)

Le fichier `.shapr` complet reste dans l’application : son export est bloqué par l’offre Free affichée. Les captures natives, le STEP de la carte positionnée et sa matrice de placement sont disponibles dans [Assemblage_V5](Assemblage_V5/README.md).

## Présentation debout avec sonde

[Vue et décor](Presentation/README.md) : caméra redressée, terre, plante et modèle d’encombrement de la sonde Adafruit STEMMA #4026 du schéma. Les fixations, le câble et la protection contre l’eau restent à concevoir.

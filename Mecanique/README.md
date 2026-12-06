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

Utiliser le [STEP assemblé V5 GEO010](../pot_fleur_v5_provisoire/exports_3D/SmartPot_V5_assemblee.step), avec [vue du dessous](../pot_fleur_v5_provisoire/exports_3D/V5_dessous.png). Vérifier le dégagement de R10/R11 au dos et les deux fixations. Ce montage final reste à réaliser et valider.

Les anciens modèles de carte et assemblages sont conservés dans [old/Mecanique](../old/Mecanique/).

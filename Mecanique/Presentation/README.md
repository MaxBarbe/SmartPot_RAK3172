# Présentation du pot debout — 6 décembre 2026

![Pot, plante et sonde en couleurs](SmartPot_couleur.png)

[Modèle 3D coloré GLB](SmartPot_scene_couleur.glb) · [Modèle coloré 3MF](SmartPot_scene_couleur.3mf) · [Capture native Shapr3D en gris](Pot_V5_debout_plante_sonde.png)

Scène ajoutée dans le projet natif Shapr3D `Pot_fleur_V5_GEO010`, synchronisation confirmée dans l’application. La caméra est redressée ; le repère géométrique du pot et la position relative du PCB restent inchangés. Les lignes sur les surfaces étaient les arêtes d’affichage : elles sont masquées dans cette capture.

## Éléments ajoutés

- Terre illustrative : volume tronconique, surface 16 mm sous la cote maximale du rebord, sans texture.
- Plante décorative avec tige et neuf feuilles ; aucune espèce particulière ni simulation biologique.
- Sonde simplifiée **Adafruit STEMMA Soil Sensor #4026**, explicitement nommée dans `pot_fleur_v5_provisoire/capteur.kicad_sch`. Encombrement de référence 76,2 × 14 × 7 mm selon la [fiche fabricant](https://www.adafruit.com/product/4026). La forme des composants et du connecteur est indicative, sans perçages ni câble. La tête électronique est au-dessus de la terre.

Le STL a été importé en **millimètres** dans Shapr3D. Le 3MF conserve les objets et couleurs pour les logiciels compatibles ; cette version de Shapr3D refuse son import. La capture native affiche le maillage en gris. `generer_scene.py` reproduit le décor. Ces fichiers contiennent uniquement le décor et la sonde ; le pot et la carte sont déjà présents dans le projet natif.

## Avis sur le modèle du pot

La silhouette évasée et les bords arrondis sont cohérents pour une présentation. L’aspect couché provenait du repère et de la caméra ; la vue a été corrigée sans déformer le pot. Le modèle reste une proposition, pas un assemblage prêt à fabriquer.

Avant fabrication : concevoir les fixations de la V5, contrôler le dégagement des connecteurs et R10/R11, définir un passage protégé pour le câble de la sonde, séparer l’eau de l’électronique et vérifier l’épaisseur des parois. Aucun trou de drainage n’est ajouté au-dessus de la carte. Choisir un drainage déporté ou une cuve étanche selon l’usage. L’influence du pot et de la terre humide sur l’antenne n’est pas validée.

## Couleurs

Pot terre cuite `#B86D48`, terre `#69432C`, feuillage vert et sonde vert foncé. Le rendu est calculé à partir des triangles réels du pot original et du décor, avec éclairage et normales lissées ; ce n’est pas une capture native de Shapr3D. Aucune géométrie n’a été déformée pour la coloration.

Le GLB et le 3MF contiennent le pot, la terre, la plante et la sonde, sans la carte cachée sous le pot. Le GLB a son axe vertical Y et utilise les mètres ; le 3MF conserve le repère natif et les millimètres. La scène complète avec la carte reste dans Shapr3D.

La fonction Visualisation de Shapr3D indique qu’un forfait payant est nécessaire pour enregistrer les visualisations. L’application s’est interrompue pendant la saisie des couleurs : leur enregistrement dans le projet natif n’est pas confirmé. Aucun abonnement payant n’a été activé. Les fichiers colorés séparés sont reproductibles avec `colorer_scene.py`.

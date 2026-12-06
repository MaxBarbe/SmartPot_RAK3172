# SmartPot V5 — pot de fleur connecté LoRaWAN 868 MHz

Projet de **Maxime [MaxBarbe](https://github.com/MaxBarbe)** — Master M2. Présentation actualisée le **6 décembre 2026**. La **V5 est la seule version active présentée ici** ; elle reste provisoire tant que les validations RF et d’alimentation ne sont pas terminées.

[Ouvrir le projet KiCad V5](pot_fleur_v5_provisoire/pot_fleur.kicad_pro) · [PCB](pot_fleur_v5_provisoire/pot_fleur.kicad_pcb) · [Schéma PDF](pot_fleur_v5_provisoire/docs/Schema_V5_provisoire.pdf) · [Détails V5](pot_fleur_v5_provisoire/README.md) · [Travail restant](docs/ETAT_DU_PROJET.md)

## Carte V5 en 3D

![Carte V5 assemblée avec antenne GEO010](pot_fleur_v5_provisoire/exports_3D/V5_dessus.png)

[STEP de la carte assemblée](pot_fleur_v5_provisoire/exports_3D/SmartPot_V5_assemblee.step) · [Vue du dessous et R10/R11](pot_fleur_v5_provisoire/exports_3D/V5_dessous.png).

Carte **30 × 60 × 0,8 mm**, quatre couches, **52 empreintes**, connecteurs latéraux et deux trous de fixation. RAK3172 pour la radio, BQ25570 pour la récupération d’énergie et SHT40 pour les mesures environnementales. Les composants RF et le pont de surveillance ajouté sont en 0603. Les DNP sont exclus du STEP assemblé ; le supercondensateur externe n’est pas modélisé.

## Routage et schéma

![Routage V5 GEO010 sans affichage des plans](pot_fleur_v5_provisoire/docs/Routage_V5_sans_plans.png)

Les plans restent présents sur le PCB ; cette vue les masque pour rendre les pistes lisibles.

| Contrôle enregistré après intégration GEO010, le 2 décembre 2026 | Résultat |
|---|---:|
| ERC : erreurs et avertissements | **0** |
| DRC : violations | **0** |
| Connexions manquantes | **0** |
| Écarts schéma / PCB | **0** |
| Empilage fabricant confirmé | **Non** |
| RF de la carte assemblée validée | **Non** |

[Rapport DRC](pot_fleur_v5_provisoire/docs/DRC_V5.json) · [Rapport ERC](pot_fleur_v5_provisoire/docs/ERC_V5.json) · [Brochage](pot_fleur_v5_provisoire/docs/Brochage_connecteurs_V5.csv).

La ligne RF de largeur **0,229278 mm** repose sur un empilage provisoire. Son impédance et ses transitions restent à vérifier avec les données du fabricant. L’absence de violation DRC ne valide pas l’adaptation RF.

## Calcul KiCad de la ligne RF à 50 Ω

Le calcul enregistré dans l’outil « Lignes de transmission » de KiCad utilise une **ligne microstrip**, à **868 MHz**, avec FR4 **εr = 4,3**, tanδ = 0,02, cuivre **35 µm** et distance **F.Cu → plan de masse In1.Cu = 0,127 mm**. Pour **Z0 = 50 Ω**, la largeur synthétisée est **0,229278 mm**. La V5 conserve cette largeur et cet empilage provisoire.

![Calcul de ligne microstrip à 50 Ω dans KiCad](pot_fleur_v5_provisoire/docs/Calcul_RF_KiCad_50ohm.png)

Capture historique du calcul, paramètres comparés au PCB V5 le 6 décembre 2026. **Le dimensionnement à 50 Ω a bien été effectué** ; il reste à faire confirmer ces matériaux et épaisseurs par le fabricant. Il décrit la portion uniforme au-dessus du plan de masse, pas l’impédance de tous les pads, composants et raccords de l’antenne. La capture indique L = 0 : ses pertes nulles ne représentent donc pas les pertes de la ligne réelle. Le port CST réglé à 50 Ω et le calcul d’impédance de la ligne sont deux éléments distincts.

## Antenne GEO010 de la V5

A1 utilise **SmartPot_RF:CST_IFA_868MHz_GEO010_V5**, correspondant à la géométrie GEO010 accordée numériquement à 868 MHz : alimentation X = 52,668427 mm, entrée de 7 mm, `tip_trim` = 3,636176 mm et extrémité ouverte de 10,415370 mm.

![Marqueur natif CST à 868 MHz](CST/ANTENNE_GEO010_REFERENCE/captures/CST_S11_868_natif.png)

**Oui : cette géométrie est celle du calcul S11 de −40,26 dB à 868 MHz.** Il s’agit d’un calcul de l’antenne isolée avec support et masse de référence, sur 30 240 cellules. **La convergence spatiale n’est pas obtenue** : d’autres maillages donnent −3,49 et −13,60 dB. La V5 assemblée n’a pas été simulée ; −40,26 dB n’est pas une performance garantie sur la carte réelle, et ce n’est pas un gain en dBi.

[Étude et limites CST](CST/ANTENNE_GEO010_REFERENCE/README.md) · [Projet CST à 868 MHz](CST/ANTENNE_GEO010_REFERENCE/modeles/Antenne_GEO010_868_PROVISOIRE.cst) · [Empreinte A1 intégrée](pot_fleur_v5_provisoire/footprints/SmartPot_RF.pretty/CST_IFA_868MHz_GEO010_V5.kicad_mod) · [Livraison antenne seule](ANTENNE_KICAD/GEO010_868/README.md) · [Audit d’intégration](pot_fleur_v5_provisoire/docs/Antenne_GEO010_868_V5.json).

## Énergie et veille

Le pont ROK fixe des seuils nominaux de **3,521 / 3,821 V** sur le stockage. La charge est limitée à environ **4,014 V** et la sortie buck à **3,361 V**. VBAT_OK est reliée à l’entrée **PA7 du RAK via R10=120 kΩ et R11=470 kΩ**, au dos. La veille/réveil doit encore être programmée et testée ; VOUT_EN ne coupe pas automatiquement l’alimentation dans ce montage.

La mesure annoncée de **3,8 V du panneau** ne fixe pas la tension admissible du supercondensateur. Sa référence, sa capacité, sa tension maximale, son ESR et sa fuite restent à confirmer.

[Valeurs et cycle expliqués](pot_fleur_v5_provisoire/docs/Hysteresis_V5.md) · [Calculs et hypothèses](pot_fleur_v5_provisoire/docs/Audit_hysteresis_V5.json) · [Classeur TI SLUC484](references/TI_BQ25570/README.md).

## Pot et intégration mécanique

![Pot debout avec terre, plante et sonde STEMMA](Mecanique/Presentation/SmartPot_couleur.png)

Rendu coloré des maillages du pot et du décor, avec terre, plante et sonde **Adafruit STEMMA #4026** issue du schéma. Les éléments ajoutés sont illustratifs ; [fichiers et limites mécaniques](Mecanique/Presentation/README.md).

![Pot et carte V5 dans Shapr3D](Mecanique/Assemblage_V5/Pot_V5_oblique.png)

La copie native **Pot_fleur_V5_GEO010** a été créée dans Shapr3D le 6 décembre 2026 à partir du pot original, conservé. La V5 est centrée sous le pot, composants vers l’extérieur ; les anciennes cartes sont masquées. Ce placement est une proposition : fixations, hauteur du socle, dégagement des composants arrière et influence du pot sur l’antenne restent à valider.

[Vue du dessous](Mecanique/Assemblage_V5/Pot_V5_dessous.png) · [STEP V5 positionné](Mecanique/Assemblage_V5/SmartPot_V5_position_sous_pot.step) · [Placement et limites](Mecanique/Assemblage_V5/README.md) · [Pot 3MF](Mecanique/Pot_fleur/Pot_fleur.3mf) · [Détails mécaniques](Mecanique/README.md).

## Reprendre la V5

1. Cloner le dépôt ou récupérer les changements sans écraser ses modifications locales.
2. Ouvrir **`pot_fleur_v5_provisoire/pot_fleur.kicad_pro`** dans KiCad.
3. Pour CST, utiliser `Antenne_GEO010_868_PROVISOIRE.cst` avec son dossier compagnon ; lire les limites de convergence avant d’interpréter les résultats.
4. Suivre la [liste de validation](docs/ETAT_DU_PROJET.md) avant fabrication.

Les anciennes cartes, études d’antennes, exports et sauvegardes sont conservés dans **[old/](old/README.md)**. [Références pédagogiques](references/EDU_RAK_2026/README.md) · [Crédits et origine](CREDITS.md).

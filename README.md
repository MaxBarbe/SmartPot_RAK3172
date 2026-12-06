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

![Pot conçu par Maxime](Mecanique/Pot_fleur/pot-fleur-vue.png)

[Pot 3MF](Mecanique/Pot_fleur/Pot_fleur.3mf) · [Pot STL](Mecanique/Pot_fleur/Pot_fleur.stl) · [Détails mécaniques](Mecanique/README.md). Le montage final de la V5 dans le pot et son influence sur l’antenne restent à vérifier.

## Reprendre la V5

1. Cloner le dépôt ou récupérer les changements sans écraser ses modifications locales.
2. Ouvrir **`pot_fleur_v5_provisoire/pot_fleur.kicad_pro`** dans KiCad.
3. Pour CST, utiliser `Antenne_GEO010_868_PROVISOIRE.cst` avec son dossier compagnon ; lire les limites de convergence avant d’interpréter les résultats.
4. Suivre la [liste de validation](docs/ETAT_DU_PROJET.md) avant fabrication.

Les anciennes cartes, études d’antennes, exports et sauvegardes sont conservés dans **[old/](old/README.md)**. [Références pédagogiques](references/EDU_RAK_2026/README.md) · [Crédits et origine](CREDITS.md).

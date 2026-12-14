# SmartPot V5 - VERSION PROVISOIRE routée

Copie de travail de la V4, créée le 29 novembre 2026. Ouvrir `pot_fleur.kicad_pro`, puis le schéma ou le PCB. La V4 source est conservée.

Routage terminé pour ces corrections : **50 empreintes** apres retrait du pont R10/R11 le 14 decembre 2026, avec tous les réseaux raccordés. Les liaisons électroniques non modifiées reprennent le routage V4 ; EN et le stockage sont repris localement. La chaîne RF est ensuite réalignée et raccourcie, de 20,32 à 15,24 mm de pistes. Cette mention « routée » ne vaut pas validation RF ou autorisation de fabrication.

Cette V5 KiCad est distincte du dossier archivé `old/CST/V5_ADAPTATION_868` : celui-ci est une ancienne proposition de simulation L/C. Ses valeurs 4,3 nH / 3,9 pF ne sont pas appliquées ici.

## Etat actuel - revision du 14 decembre 2026

- Pont R10/R11 et liaison PA7/VBAT_OK supprimes ; deux broches marquees NC. Aucun raccord direct n'est ajoute. Les paragraphes dates du 2 decembre ci-dessous decrivent l'historique et ne s'appliquent plus a cette liaison.
- Panneau indique : **AK50X50**, sur J10. Caracteristiques electriques du panneau a confirmer par sa fiche fabricant.
- Stockage externe : **CDA LIC0813Q3R8106**, **10 F / 3.8 V / 11 mWh**, plage **2.5-3.8 V**, corps D8 x 13 mm. Le LIC reste deporte sur J19 ; son pas radial 3.5 mm n'est pas le pas 2.54 mm de J19.
- **Incompatibilite electrique restante** : limite de charge actuelle 4.014 V > 3.8 V ; protection UV interne d'environ 1.95 V < 2.5 V. Ne pas utiliser ce LIC avec ces reglages sans correction de la charge et de la protection basse. Les resistances de seuil n'ont pas ete modifiees dans cette revision.
- Cartouches des quatre feuilles : titre, V5, 2026-12-14, Maxime Barbe ; cartouche PCB egalement complete.
- Boutons identifies en serigraphie sur la face composants : **RESET (SW2)** et **BOOT (SW1)**.
- Serigraphie : `FR4 0.8 mm`, GND/VCC+ sur J19 ; `VCC+` designe VBAT_STORAGE, pas PWR. Polarites et reference J10 descendues sous les pastilles.
- ERC : 0 violation ; DRC : 0 violation, 0 connexion manquante, 0 ecart schema/PCB. Ces controles ne valident pas la compatibilite de charge du LIC.

[Etat de l'hysteresis et stockage](docs/Hysteresis_V5.md) · [Fiche CDA](https://en.cda-cap.com/wp-content/uploads/2025/08/EN_Bus_Elx_DS_4018_LIC_Series.pdf).

## Antenne GEO010 retenue pour la V5 — 868 MHz

La géométrie **GEO010 accordée à 868 MHz** est le choix retenu pour l'antenne A1 de la V5. Le PCB, l'empreinte locale et le schéma utilisent désormais **SmartPot_RF:CST_IFA_868MHz_GEO010_V5**.

![Capture native CST : S11 à 868 MHz sur le maillage de travail](../CST/ANTENNE_GEO010_REFERENCE/captures/CST_S11_868_natif.png)

**Lecture du marqueur CST : 868 MHz / −40,26 dB.** Ce résultat concerne l'antenne isolée avec son support et sa masse de référence, sur le maillage de travail de 30 240 cellules. **La convergence spatiale n'est pas obtenue** : les contrôles donnent −3,49 dB et −13,60 dB à 868 MHz. Le choix de géométrie est fixé pour la V5 ; la valeur −40,26 dB n'est pas une performance RF validée de la carte assemblée.

<p align="center"><img src="../CST/ANTENNE_GEO010_REFERENCE/captures/CST_antenne_geometrie_recadree.png" alt="Géométrie native CST GEO010, support FR4 et masse de référence" width="300"></p>

Vue native CST recadrée uniquement pour la lecture, sans redessin. [Original haute résolution](../CST/ANTENNE_GEO010_REFERENCE/captures/CST_antenne_geometrie_original.png) · [Traçabilité du recadrage](../CST/ANTENNE_GEO010_REFERENCE/captures/recadrage.json).

[Étude CST et limites](../CST/ANTENNE_GEO010_REFERENCE/README.md) · [Projet CST retenu](../CST/ANTENNE_GEO010_REFERENCE/modeles/Antenne_GEO010_868_PROVISOIRE.cst) · [Empreinte intégrée à la V5](footprints/SmartPot_RF.pretty/CST_IFA_868MHz_GEO010_V5.kicad_mod) · [Livraison antenne seule pour KiCad](../ANTENNE_KICAD/GEO010_868/README.md) · [Audit d'intégration V5](docs/Antenne_GEO010_868_V5.json).

Contrôles natifs KiCad 10.0.6 réalisés après intégration GEO010 : **ERC/DRC à zéro**, aucune connexion manquante ni écart schéma/PCB après remplissage des plans. Vues de routage, PDF, netlist et STEP actualisés. Aucun calcul RF de la V5 assemblée n'est présenté.

## Modèle 3D actualisé

[STEP de la carte assemblée](exports_3D/SmartPot_V5_assemblee.step) · [Vue du dessous](exports_3D/V5_dessous.png).

![V5 assemblée avec GEO010](exports_3D/V5_dessus.png)

Les exports de carte sont actualises apres retrait de R10/R11 ; les anciens assemblages mecaniques peuvent encore contenir la revision precedente.

## Calculateur TI et stockage à confirmer

[Classeur Excel officiel TI SLUC484](../references/TI_BQ25570) ajouté sans modification. La mesure annoncée de 3,8 V du panneau ne fixe pas la tension admissible du supercondensateur. Référence et caractéristiques du stockage restent à confirmer avant validation des seuils.

## Historique : veille par hysteresis du 2 decembre 2026 (liaison retiree)

VBAT_OK pilote maintenant l’entrée PA7 via R10=120 kΩ et R11=470 kΩ, en 0603 au dos. Seuils nominaux conservés : **3,521 / 3,821 V**. Le pont de charge ROV1/ROV2 passe à 5,62 / 6,81 MΩ (limite 4,014 V). **Le programme de veille/réveil reste à implémenter et tester.**

[Explication complète et cycle](docs/Hysteresis_V5.md) · [Calculs et hypothèses](docs/Audit_hysteresis_V5.json) · [Schéma PDF actualisé](docs/Schema_V5_provisoire.pdf).

## Changements réalisés

| Point | V4 | V5 provisoire |
| --- | --- | --- |
| U3.5, EN actif bas | Entrée sans commande définie | Liaison permanente à GND, routée vers le pad de masse du QFN |
| Stockage J19 | J19.2 sur VSTOR, réseau nommé VOUT_EN | J19.2 sur VBAT_STORAGE, relié à U3.18 ; J19.1 reste GND |
| Connecteur J19 | Nom générique | Valeur STOCKAGE_VBAT_EXT et annotation de stockage externe |
| Repère J2.4 | Étiquette PB5 sur la broche PA15 | Étiquette PA15, correspondant à U1.3 |
| Réseau VSTOR | Nommé VOUT_EN malgré ses autres fonctions | Renommé VSTOR ; VOC_SAMP et VOUT_EN restent reliés à VSTOR |

Le nouveau raccord J19 est routé sur B.Cu vers le réseau VBAT, avec un via d'accès près de C4. Les dégagements ont été contrôlés après remplissage des plans. La masse de la broche EN bénéficie d'une connexion pleine au plan local.

La commande externe d'EN est facultative. La datasheet TI recommande de relier EN à VSS/GND lorsqu'on ne souhaite pas la commander ; elle ne garantit pas ici un fonctionnement avec EN flottante. Cette V5 choisit donc un fonctionnement actif permanent, sans ajout de bouton.

## Ce qui doit encore être choisi ou mesuré

- **Stockage externe obligatoire pour cette configuration** : raccorder un élément rechargeable approprié entre J19.2 (positif VBAT) et J19.1 (GND), avec au moins 100 µF de capacité équivalente selon TI. Sa capacité réelle, sa tension admissible, sa fuite, son ESR et sa compatibilité avec les seuils doivent être déterminées. Ce connecteur n'est pas destiné à une pile non rechargeable.
- C22 reste DNP conformément au choix du projet. L'ancienne valeur 100 µF ne constitue pas une référence d'achat validée en 0603. C4 seul (100 nF) ne remplace pas le stockage externe.
- Vérifier les seuils BQ25570, la tension réelle PWR, le démarrage à stockage vide et les appels de courant en émission. J5/J6 doivent avoir une liaison ou un instrument adapté pour fermer leurs trajets série.
- Faire le bilan d'énergie avec le panneau réel et la cadence de mesure/émission ; les dimensions du panneau ne suffisent pas à garantir l'autonomie.
- Confirmer l'empilage du fabricant et mesurer ou resimuler l'adaptation RF. La largeur 0,229278 mm demeure provisoire.

Vue du dos : [R10/R11 et routage](docs/Routage_V5_dos.png).

## Calcul KiCad de la ligne RF à 50 Ω

Le calcul enregistré dans l’outil « Lignes de transmission » de KiCad utilise une **ligne microstrip**, à **868 MHz**, avec FR4 **εr = 4,3**, tanδ = 0,02, cuivre **35 µm** et distance **F.Cu → plan de masse In1.Cu = 0,127 mm**. Pour **Z0 = 50 Ω**, la largeur synthétisée est **0,229278 mm**. La V5 conserve cette largeur et cet empilage provisoire.

![Calcul de ligne microstrip à 50 Ω dans KiCad](docs/Calcul_RF_KiCad_50ohm.png)

Capture historique du calcul, paramètres comparés au PCB V5 le 6 décembre 2026. **Le dimensionnement à 50 Ω a bien été effectué** ; il reste à faire confirmer ces matériaux et épaisseurs par le fabricant. Il décrit la portion uniforme au-dessus du plan de masse, pas l’impédance de tous les pads, composants et raccords de l’antenne. La capture indique L = 0 : ses pertes nulles ne représentent donc pas les pertes de la ligne réelle. Le port CST réglé à 50 Ω et le calcul d’impédance de la ligne sont deux éléments distincts.

## Partie RF et limites

R4, J3, C6, R6 et L1 sont réalignés. Le trajet RF comporte maintenant **6 segments horizontaux / verticaux sur F.Cu**, sans via signal : **15,24 mm au lieu de 20,32 mm**, hors traversée des composants. La largeur provisoire reste 0,229278 mm. R4/R6 restent à 0 ohm ; C6/L1/J3 restent DNP et les passifs RF restent en 0603.

L'antenne A1 utilise maintenant CST_IFA_868MHz_GEO010_V5 : entrée X = 52,668427 mm, longueur d'entrée 7 mm, tip_trim = 3,636176 mm et brin ouvert de 10,415370 mm. Les autres pads, l'origine, les réseaux, les pistes, vias et zones du PCB sont conservés. Le contact cuivre de la piste existante avec la nouvelle entrée est préservé ; son axe est décalé de 0,281573 mm par rapport au port du modèle isolé. Cette intégration demande une validation RF de la carte.

![Détail historique de la ligne RF avant révision GEO010, plans masqués](docs/RF_V5_droite.png)

[Audit de la révision RF](docs/Revision_RF_droite.json).

Les **11 anciennes exclusions de remplissage F.Cu qui suivaient la RF V4** sont supprimées et remplacées par **6 zones suivant les pistes V5 réelles**, à 0,65 mm de part et d'autre de leur axe. Ces hachures sont des règles interdisant les plans de cuivre, pas des pistes. L'exclusion sous l'antenne et son entrée sont conservées. Les plans avaient été remplis et le DRC repassé à zéro avant la révision GEO010. [Audit des zones RF](docs/Correction_zones_RF_V5.json).

La nouvelle liaison VBAT et la connexion de masse modifient localement le cuivre : cette V5 n'a pas été simulée dans CST et aucun résultat S11 V4 n'est une validation de la V5. Aucun objectif -14 dB n'est annoncé comme atteint. Pas d'exports de fabrication fournis comme version validée.

## Contrôles et documents

- [DRC du PCB GEO010](docs/DRC_V5.json) : 0 violation, 0 connexion manquante et 0 écart schéma/PCB après intégration et remplissage des plans.
- [ERC du schéma](docs/ERC_V5.json) : **0 erreur et 0 avertissement**. Les causes sont corrigées, sans modifier les niveaux de sévérité ni les exclusions du projet : VBAT_OK est relié à PA7 via le pont R10/R11, sans NC sur ces deux broches ; le marqueur flottant et sa branche inutilisée sont retirés ; le bus utilise uniquement SDA et SCL ; le symbole BQ25570 est publié dans `symbols/SmartPot_Power.kicad_sym`, identique au cache de schéma avec son brochage conservé. Les NC physiques 9 et 17 restent reliées au PowerPAD/GND conformément à TI.
- [Audit des modifications](docs/Audit_modifications_V5.json).
- [Schéma PDF V5](docs/Schema_V5_provisoire.pdf).
- [Vue du routage](docs/Routage_V5.svg).
- [Aperçu du routage sans plans, pour la lecture](docs/Routage_V5_sans_plans.png) ; les plans restent présents dans le PCB.
- [Brochage des connecteurs](docs/Brochage_connecteurs_V5.csv), notamment J19 : 1 = GND ; 2 = positif du stockage VBAT.
- [Netlist exportée](docs/netlist_V5.xml).

Références techniques : [datasheet TI BQ25570](https://www.ti.com/lit/ds/symlink/bq25570.pdf), fonctions des broches et section 8.1.3 sur le stockage ; [brochage RAK3172](https://docs.rakwireless.com/product-categories/wisduo/rak3172-module/datasheet/).

### Sérigraphie — remarques de Dorian Diana du 9 décembre 2026

Correction du 10 décembre : ajout de `SmartPot V5` et de `Maxime Barbe` sur les deux faces et des noms/numéros des broches au dos, près des connecteurs : UART2 (RX2/TX2), I2C (SDA/SCL), alimentation, GPIO, panneau et stockage VBAT. Les noms RX2/TX2 correspondent aux signaux du RAK, sans inversion. Les références des composants sont conservées et déplacées lorsque nécessaire pour dégager les inscriptions.

Contrôle KiCad : 0 violation DRC, 0 connexion manquante, 0 écart de parité schéma/PCB. Les pistes, vias, positions des empreintes et réseaux des pads sont identiques avant/après cette correction. Ce contrôle porte sur la sérigraphie et ne remplace pas les validations RF et matérielles restantes.

- [Vue du dos avec les inscriptions](docs/Serigraphie_V5_dos.png)
- [Sérigraphie vectorielle du dos](docs/Serigraphie_V5_dos.svg)
- [Rapport DRC](docs/DRC_V5_serigraphie_2026-12-10.json)

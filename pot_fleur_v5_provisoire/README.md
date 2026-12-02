# SmartPot V5 - VERSION PROVISOIRE routée

Copie de travail de la V4, créée le 29 novembre 2026. Ouvrir `pot_fleur.kicad_pro`, puis le schéma ou le PCB. La V4 source est conservée.

Routage terminé pour ces corrections : **52 empreintes**, dont R10/R11 au dos pour la surveillance du stockage, avec tous les réseaux raccordés. Les liaisons électroniques non modifiées reprennent le routage V4 ; EN et le stockage sont repris localement. La chaîne RF est ensuite réalignée et raccourcie, de 20,32 à 15,24 mm de pistes. Cette mention « routée » ne vaut pas validation RF ou autorisation de fabrication.

Cette V5 KiCad est distincte du dossier `CST/V5_ADAPTATION_868` : celui-ci est une ancienne proposition de simulation L/C. Ses valeurs 4,3 nH / 3,9 pF ne sont pas appliquées ici.

## Modèle 3D actualisé

[STEP de la carte assemblée](exports_3D/SmartPot_V5_assemblee.step) · [Vue du dessous](exports_3D/V5_dessous.png).

![V5 assemblée](exports_3D/V5_dessus.png)

## Calculateur TI et stockage à confirmer

[Classeur Excel officiel TI SLUC484](../references/TI_BQ25570/) ajouté sans modification. La mesure annoncée de 3,8 V du panneau ne fixe pas la tension admissible du supercondensateur. Référence et caractéristiques du stockage restent à confirmer avant validation des seuils.

## Veille par hystérésis — ajout du 2 décembre 2026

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

## Partie RF et limites

R4, J3, C6, R6 et L1 sont réalignés. Le trajet RF comporte maintenant **6 segments horizontaux / verticaux sur F.Cu**, sans via signal : **15,24 mm au lieu de 20,32 mm**, hors traversée des composants. La largeur provisoire reste 0,229278 mm. R4/R6 restent à 0 ohm ; C6/L1/J3 restent DNP et les passifs RF restent en 0603.

Les retours GND sont repris à proximité des composants. Les vias de couture qui entraient en conflit avec la ligne ou les nouvelles plages de soudure sont retirés ou déplacés, puis les plans sont remplis à nouveau. Le contour d'occupation F.CrtYd de l'antenne suit désormais la zone réservée et sa languette GND, au lieu d'englober un rectangle vide devant l'antenne. Le cuivre des pads d'antenne et les surfaces d'exclusion propres à l'antenne sont comparés à la V4 : ils sont inchangés. L'empreinte locale est nommée `CST_IFA_868MHz_3QUARTS_V5` pour refléter ce changement de contour d'occupation.

![Détail de la ligne RF réalignée, plans masqués](docs/RF_V5_droite.png)

[Audit de la révision RF](docs/Revision_RF_droite.json).

Les **11 anciennes exclusions de remplissage F.Cu qui suivaient la RF V4** sont supprimées et remplacées par **6 zones suivant les pistes V5 réelles**, à 0,65 mm de part et d'autre de leur axe. Ces hachures sont des règles interdisant les plans de cuivre, pas des pistes. L'exclusion sous l'antenne et son entrée sont conservées. Les plans ont été remplis et le DRC repassé à zéro. [Audit des zones RF](docs/Correction_zones_RF_V5.json).

La nouvelle liaison VBAT et la connexion de masse modifient localement le cuivre : cette V5 n'a pas été simulée dans CST et aucun résultat S11 V4 n'est une validation de la V5. Aucun objectif -14 dB n'est annoncé comme atteint. Pas d'exports de fabrication fournis comme version validée.

## Contrôles et documents

- [DRC du PCB](docs/DRC_V5.json) : 0 violation, 0 connexion manquante, 0 écart schéma/PCB avec les règles configurées, après remplissage des zones.
- [ERC du schéma](docs/ERC_V5.json) : **0 erreur et 0 avertissement**. Les causes sont corrigées, sans modifier les niveaux de sévérité ni les exclusions du projet : VBAT_OK est relié à PA7 via le pont R10/R11, sans NC sur ces deux broches ; le marqueur flottant et sa branche inutilisée sont retirés ; le bus utilise uniquement SDA et SCL ; le symbole BQ25570 est publié dans `symbols/SmartPot_Power.kicad_sym`, identique au cache de schéma avec son brochage conservé. Les NC physiques 9 et 17 restent reliées au PowerPAD/GND conformément à TI.
- [Audit des modifications](docs/Audit_modifications_V5.json).
- [Schéma PDF V5](docs/Schema_V5_provisoire.pdf).
- [Vue du routage](docs/Routage_V5.svg).
- [Aperçu du routage sans plans, pour la lecture](docs/Routage_V5_sans_plans.png) ; les plans restent présents dans le PCB.
- [Brochage des connecteurs](docs/Brochage_connecteurs_V5.csv), notamment J19 : 1 = GND ; 2 = positif du stockage VBAT.
- [Netlist exportée](docs/netlist_V5.xml).

Références techniques : [datasheet TI BQ25570](https://www.ti.com/lit/ds/symlink/bq25570.pdf), fonctions des broches et section 8.1.3 sur le stockage ; [brochage RAK3172](https://docs.rakwireless.com/product-categories/wisduo/rak3172-module/datasheet/).

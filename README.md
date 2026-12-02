# SmartPot — pot de fleur connecté LoRaWAN 868 MHz

Projet de **Maxime — [MaxBarbe](https://github.com/MaxBarbe)**, développé dans le cadre du Master M2 : carte RAK3172, gestion d’énergie BQ25570, capteur SHT40, antenne imprimée et pot modélisé en 3D.

**Mise à jour du 2 décembre 2026.** La carte de travail est la **V5 — version provisoire**, avec 52 empreintes sur quatre couches, surveillance VBAT_OK et antenne GEO010 sélectionnée à 868 MHz. La RF, le stockage réel et l’autonomie restent à valider avant fabrication. Les contrôles natifs ERC/DRC sont à zéro après intégration de GEO010 ; vues et STEP V5 sont actualisés.

[Projet KiCad V5 provisoire](pot_fleur_v5_provisoire/pot_fleur.kicad_pro) · [PCB V5](pot_fleur_v5_provisoire/pot_fleur.kicad_pcb) · [Modifications et limites](pot_fleur_v5_provisoire/README.md) · [Schéma PDF](pot_fleur_v5_provisoire/docs/Schema_V5_provisoire.pdf) · [Routage](pot_fleur_v5_provisoire/docs/Routage_V5.svg)

La V4 reste conservée comme référence. Son modèle CST M2 donnait **S11 = −8,97 dB à 868 MHz**, avec convergence non démontrée ; ce résultat ne valide pas la V5. Le dossier **V5 CST d’adaptation** du 28 octobre est une étude distincte : ses valeurs L/C ne sont pas appliquées dans cette V5 KiCad.

[Référence KiCad V4](pot_fleur_v4_nouvelle_antenne/README.md) · [Simulation V4 M2](CST/V4_U112_868/README.md) · [Étude V5 CST](CST/V5_ADAPTATION_868/README.md) · [Anciennes versions](old/README.md)

## Antenne GEO010 retenue pour la V5 — 868 MHz

La géométrie **GEO010 accordée à 868 MHz** est le choix retenu pour l'antenne A1 de la V5. Le PCB, l'empreinte locale et le schéma utilisent désormais **SmartPot_RF:CST_IFA_868MHz_GEO010_V5**.

![Capture native CST : S11 à 868 MHz sur le maillage de travail](CST/ANTENNE_GEO010_REFERENCE/captures/CST_S11_868_natif.png)

**Lecture du marqueur CST : 868 MHz / −40,26 dB.** Ce résultat concerne l'antenne isolée avec son support et sa masse de référence, sur le maillage de travail de 30 240 cellules. **La convergence spatiale n'est pas obtenue** : les contrôles donnent −3,49 dB et −13,60 dB à 868 MHz. Le choix de géométrie est fixé pour la V5 ; la valeur −40,26 dB n'est pas une performance RF validée de la carte assemblée.

<p align="center"><img src="CST/ANTENNE_GEO010_REFERENCE/captures/CST_antenne_geometrie_recadree.png" alt="Géométrie native CST GEO010, support FR4 et masse de référence" width="300"></p>

Vue native CST recadrée uniquement pour la lecture, sans redessin. [Original haute résolution](CST/ANTENNE_GEO010_REFERENCE/captures/CST_antenne_geometrie_original.png) · [Traçabilité du recadrage](CST/ANTENNE_GEO010_REFERENCE/captures/recadrage.json).

[Étude CST et limites](CST/ANTENNE_GEO010_REFERENCE/README.md) · [Projet CST retenu](CST/ANTENNE_GEO010_REFERENCE/modeles/Antenne_GEO010_868_PROVISOIRE.cst) · [Empreinte intégrée à la V5](pot_fleur_v5_provisoire/footprints/SmartPot_RF.pretty/CST_IFA_868MHz_GEO010_V5.kicad_mod) · [Livraison antenne seule pour KiCad](ANTENNE_KICAD/GEO010_868/README.md) · [Audit d'intégration V5](pot_fleur_v5_provisoire/docs/Antenne_GEO010_868_V5.json).

L’intégration GEO010 est contrôlée dans KiCad : **0 violation DRC, 0 connexion manquante, 0 écart schéma/PCB et ERC à zéro**. Le PDF, les vues et le STEP V5 sont régénérés. Aucun calcul RF de la V5 assemblée n’est présenté.

## V5 KiCad - version provisoire routée

![Routage V5 provisoire, plans masqués pour la lecture](pot_fleur_v5_provisoire/docs/Routage_V5_sans_plans.png)

Le PCB V5 conserve 52 empreintes, le contour 30 × 60 mm et les quatre couches. Le routage électronique reprend la V4, avec reprise locale d’EN et du stockage. La ligne RF est réalignée et raccourcie de 20,32 à 15,24 mm ; l’antenne A1 reprend maintenant la géométrie GEO010 décrite ci-dessus. Cette image de routage inclut GEO010 ; elle masque les plans pour la lisibilité, mais les plans restent présents dans le PCB.

[Rapport DRC V5](pot_fleur_v5_provisoire/docs/DRC_V5.json) · [Rapport ERC V5](pot_fleur_v5_provisoire/docs/ERC_V5.json) · [Audit](pot_fleur_v5_provisoire/docs/Audit_modifications_V5.json) · [Brochage des connecteurs](pot_fleur_v5_provisoire/docs/Brochage_connecteurs_V5.csv)

## V5 GEO010 en 3D et intégration mécanique

<table>
<tr>
<td align="center" width="50%"><a href="pot_fleur_v5_provisoire/README.md"><img src="pot_fleur_v5_provisoire/exports_3D/V5_dessus.png" alt="Carte SmartPot V5 GEO010, rendu natif KiCad en perspective" width="480"></a><br><strong>V5 — carte routée, antenne GEO010</strong></td>
<td align="center" width="50%"><a href="Mecanique/README.md"><img src="Mecanique/Assemblage/SmartPot_assemblage_corrige_dessous.png" alt="Placement de la carte sous le pot, assemblage mécanique historique" width="480"></a><br><strong>Pot — étude d’intégration mécanique</strong><br>Cette capture d’assemblage précède la V4.</td>
</tr>
</table>

[Carte V5 STEP](pot_fleur_v5_provisoire/exports_3D/SmartPot_V5_assemblee.step) · [Vue V5 du dessous](pot_fleur_v5_provisoire/exports_3D/V5_dessous.png) · [Carte V4 STEP](pot_fleur_v4_nouvelle_antenne/3D/SmartPot_V4_RF_provisoire.step) · [Carte V4 GLB](pot_fleur_v4_nouvelle_antenne/3D/SmartPot_V4_RF_provisoire.glb) · [Pot 3MF](Mecanique/Pot_fleur/Pot_fleur.3mf) · [Pot STL](Mecanique/Pot_fleur/Pot_fleur.stl)

La carte mesure **30 × 60 × 0,8 mm**, avec connecteurs latéraux, deux trous de fixation et emplacements RF en **0603**. Le cuivre d’antenne reste sans vernis. Les modèles mécaniques sont disponibles pour vérifier l’encombrement ; ils ne remplacent pas les modèles électromagnétiques CST.

## Routage et contrôles KiCad

| Contrôle enregistré sur la V4 | Résultat |
|---|---:|
| Violations DRC | **0** |
| Connexions manquantes | **0** |
| Défauts de parité schéma / PCB | **0** |
| Segments / vias traversants | 415 / 204 |
| Empilage fabricant confirmé | **Non** |
| Validation RF / fabrication | **En cours** |

[Vue du routage](pot_fleur_v4_nouvelle_antenne/docs/V4_routee.svg) · [Rapport DRC](pot_fleur_v4_nouvelle_antenne/docs/DRC_V4_routee.json) · [Audit piste par piste](pot_fleur_v4_nouvelle_antenne/docs/Audit_pistes_V4.csv) · [Export ODB++ V4](pot_fleur_v4_nouvelle_antenne/CST_import/SmartPot_V4_RF_PROVISOIRE_ODB.zip)

La branche supérieure de l’antenne est conservée en position **X0**, sans le décalage de +0,40 mm de l’essai historique. La piste RF a une largeur de **0,229278 mm**, calculée pour un empilage provisoire : cuivre 35 µm, FR4 εr = 4,3, distance F.Cu/In1.Cu de 0,127 mm. Les 50 Ω du trajet réel restent à vérifier avec l’empilage fabricant et les discontinuités des composants. Un DRC sans erreur ne démontre ni l’adaptation ni le rendement de l’antenne.

## Simulation de la carte V4 — résultat provisoire M2

Le modèle est reconstruit depuis le cuivre routé V4, avec quatre couches, plans, vias et raccord physique vers l’antenne. Le **port 50 Ω est à U1.12 vers GND In1**. Le long port du premier modèle d’antenne n’est pas réutilisé à travers la piste physique.

| Grandeur à 868 MHz | V4 M2 |
|---|---:|
| S11 | **−8,96572 dB** |
| Impédance d’entrée au port | **23,755 + j1,301 Ω** |
| Minimum échantillonné | −9,02577 dB à 868,9 MHz |
| Rendement de rayonnement simulé | 43,69 % |
| Rendement total simulé | 38,14 % |
| Gain réalisé maximal simulé | −2,400 dBi |
| Maillage | 770 308 cellules |
| Bande calculée | 700–1 000 MHz |
| Critère d’énergie −50 dB | Atteint |
| Convergence spatiale | **Non démontrée** |

![Comparaison des simulations V4 M1 et M2, non convergées](CST/V4_U112_868/captures/S11_V4_maillages.png)

M1 donnait −0,02676 dB à 868 MHz avec 205 387 cellules. L’écart M1/M2 reste trop grand pour annoncer un résultat convergé. M3 est préparé à 959 112 cellules, mais aucun résultat M3 n’est publié. L’objectif **S11 ≤ −14 dB à 868 MHz n’est pas atteint** dans la V4 M2 ; aucune bande sous −10 dB n’est obtenue dans la plage simulée.

[Compte rendu et limites](CST/V4_U112_868/README.md) · [Projet M2 et résultats natifs](CST/V4_U112_868/modeles/SmartPot_V4_U112_TD_M2_2019.zip) · [Exports numériques et Touchstone](CST/V4_U112_868/resultats/) · [Comparaison de maillage](CST/V4_U112_868/audits/mesh_comparison.json)

## V5 CST — adaptation proposée, résultat non publié

La V5 est une **variante de simulation dérivée de la V4 M2**, pas une nouvelle carte KiCad validée. Elle conserve la géométrie et le port côté radio, et propose :

| Emplacement | V4 KiCad de référence | Proposition V5 CST |
|---|---|---|
| R4 | 0 Ω monté | Liaison 0 Ω conservée |
| R6 | 0 Ω monté | Inductance série idéale **4,3 nH** |
| C6 | DNP | Condensateur shunt idéal **3,9 pF** |
| L1 / J3 | DNP | DNP |

L’objectif V5 est **S11 ≤ −16 dB à 868 MHz**. Le modèle publié a 807 240 cellules et deux éléments L/C idéaux ; son calcul a été lancé le 28 octobre à 14 h 08, heure de Paris. **Aucun résultat V5 n’est fourni dans le dernier commit récupéré : aucun gain d’adaptation n’est annoncé.** Les valeurs ne sont pas appliquées à la nomenclature KiCad V4 en l’absence de validation. Les parasites et pertes des composants réels devront être considérés.

[Documentation V5](CST/V5_ADAPTATION_868/README.md) · [Projet CST V5](CST/V5_ADAPTATION_868/modeles/SmartPot_V5_R6L4p3_C6C3p9_TD_M2_2019.zip) · [Audit de l’adaptation](CST/V5_ADAPTATION_868/audits/SmartPot_V5_R6L4p3_C6C3p9_TD_M2_2019_matching_audit.txt)

## Référence X0 et anciennes versions

Le point **−11,020993 dB à 868 MHz** concerne le modèle d’antenne X0 à port lumped, en fréquentiel avec cuivre PEC. Il a servi au choix de géométrie, mais ne constitue pas le résultat de la V4 alimentée depuis la radio. [Référence X0 et essai X +0,40 mm](CST/ANTENNE_868_3QUARTS/README.md).

Les cartes KiCad V1/V2/V3 et les anciens projets CST sont regroupés dans **[old/](old/README.md)**. Leurs courbes, rapports et fichiers restent disponibles pour comparaison. Les références pédagogiques sont conservées dans [references/EDU_RAK_2026](references/EDU_RAK_2026/README.md).

## Reprendre le projet

1. Récupérer le dépôt à jour : `git clone https://github.com/MaxBarbe/SmartPot_RAK3172.git`, ou `git pull --ff-only` sur une copie existante sans modifications locales.
2. Dans KiCad, ouvrir `pot_fleur_v4_nouvelle_antenne/pot_fleur.kicad_pro` ; les bibliothèques utilisent `${KIPRJMOD}`.
3. Sous Windows/CST 2019, extraire entièrement l’archive du modèle V4 M2 ou de la variante V5. Conserver le `.cst` avec son dossier compagnon, puis lire la documentation du modèle.
4. Poursuivre l’étude de convergence, confirmer l’empilage fabricant et obtenir la revue des enseignants avant fabrication. Les mesures au VNA et de rayonnement sur prototype compléteront la validation.

[État détaillé](docs/ETAT_DU_PROJET.md) · [Galerie](docs/GALERIE.md) · [Origine du projet](CREDITS.md)

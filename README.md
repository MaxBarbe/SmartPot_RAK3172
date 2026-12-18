# SmartPot V5 definitif — pot de fleur connecté LoRaWAN 868 MHz

Projet de **Maxime [MaxBarbe](https://github.com/MaxBarbe)** — Master M2. Présentation actualisée le **16 décembre 2026**. La version active est nommee **V5 definitif**. Cette designation ne constitue pas une validation electrique ou RF : les points bloquants ci-dessous restent a corriger.

[Ouvrir le projet KiCad V5](pot_fleur_v5_definitif/pot_fleur.kicad_pro) · [PCB](pot_fleur_v5_definitif/pot_fleur.kicad_pcb) · [Schéma PDF](pot_fleur_v5_definitif/docs/Schema_V5_definitif.pdf) · [Détails V5](pot_fleur_v5_definitif/README.md) · [Travail restant](docs/ETAT_DU_PROJET.md)

## Guide détaillé du projet

[Lire le guide PDF : Arduino et étapes du projet](docs/SmartPot_Guide_Arduino_et_etapes_detaillees.pdf) — **24 pages**, édition du **18 décembre 2026**. Les deux sketches Arduino, le capteur, la veille, TTN, Node-RED, InfluxDB et Grafana sont expliqués, avec les résultats observés et les validations restantes.

## Projet en cinq étapes

1. [Carte électronique et antenne](Etapes/01_Carte_et_antenne/README.md)
2. [Capteur et communication LoRaWAN](Etapes/02_Capteur_et_LoRaWAN/README.md)
3. [Historique et graphiques](Etapes/03_Historique_et_graphiques/README.md)
4. [Mode veille — deuxième sketch](Etapes/04_Mode_veille/README.md)
5. [Énergie et intégration finale](Etapes/05_Energie_et_integration/README.md)

[Ouvrir le classement et les fichiers de chaque étape](Etapes/README.md).

## Carte V5 en 3D

![Carte V5 assemblée avec antenne GEO010](pot_fleur_v5_definitif/exports_3D/V5_dessus.png)

[STEP de la carte assemblée](pot_fleur_v5_definitif/exports_3D/SmartPot_V5_assemblee.step) · [Vue du dessous](pot_fleur_v5_definitif/exports_3D/V5_dessous.png).

Carte **30 × 60 × 0,8 mm**, quatre couches, **50 empreintes**, connecteurs latéraux et deux trous de fixation. RAK3172 pour la radio, BQ25570 pour la récupération d’énergie et SHT40 pour les mesures environnementales. Les composants RF sont en 0603 ; le pont R10/R11 a ete retire. Les DNP sont exclus du STEP assemblé ; le supercondensateur externe n’est pas modélisé.

## Routage et schéma

![Routage V5 GEO010 sans affichage des plans](pot_fleur_v5_definitif/docs/Routage_V5_sans_plans.png)

Les plans restent présents sur le PCB ; cette vue les masque pour rendre les pistes lisibles.

| Controle KiCad actualise le 14 decembre 2026 | Résultat |
|---|---:|
| ERC : erreurs et avertissements | **0** |
| DRC : violations | **0** |
| Connexions manquantes | **0** |
| Écarts schéma / PCB | **0** |
| Empilage fabricant confirmé | **Non** |
| RF de la carte assemblée validée | **Non** |

[Rapport DRC](pot_fleur_v5_definitif/docs/DRC_V5.json) · [Rapport ERC](pot_fleur_v5_definitif/docs/ERC_V5.json) · [Brochage](pot_fleur_v5_definitif/docs/Brochage_connecteurs_V5.csv).

La ligne RF de largeur **0,229278 mm** repose sur un empilage provisoire. Son impédance et ses transitions restent à vérifier avec les données du fabricant. L’absence de violation DRC ne valide pas l’adaptation RF.

## Calcul KiCad de la ligne RF à 50 Ω

Le calcul enregistré dans l’outil « Lignes de transmission » de KiCad utilise une **ligne microstrip**, à **868 MHz**, avec FR4 **εr = 4,3**, tanδ = 0,02, cuivre **35 µm** et distance **F.Cu → plan de masse In1.Cu = 0,127 mm**. Pour **Z0 = 50 Ω**, la largeur synthétisée est **0,229278 mm**. La V5 conserve cette largeur et cet empilage provisoire.

![Calcul de ligne microstrip à 50 Ω dans KiCad](pot_fleur_v5_definitif/docs/Calcul_RF_KiCad_50ohm.png)

Capture historique du calcul, paramètres comparés au PCB V5 le 14 décembre 2026. **Le dimensionnement à 50 Ω a bien été effectué** ; il reste à faire confirmer ces matériaux et épaisseurs par le fabricant. Il décrit la portion uniforme au-dessus du plan de masse, pas l’impédance de tous les pads, composants et raccords de l’antenne. La capture indique L = 0 : ses pertes nulles ne représentent donc pas les pertes de la ligne réelle. Le port CST réglé à 50 Ω et le calcul d’impédance de la ligne sont deux éléments distincts.

## Antenne GEO010 de la V5

A1 utilise **SmartPot_RF:CST_IFA_868MHz_GEO010_V5**, correspondant à la géométrie GEO010 accordée numériquement à 868 MHz : alimentation X = 52,668427 mm, entrée de 7 mm, `tip_trim` = 3,636176 mm et extrémité ouverte de 10,415370 mm.

![Marqueur natif CST à 868 MHz](CST/ANTENNE_GEO010_REFERENCE/captures/CST_S11_868_natif.png)

**Oui : cette géométrie est celle du calcul S11 de −40,26 dB à 868 MHz.** Il s’agit d’un calcul de l’antenne isolée avec support et masse de référence, sur 30 240 cellules. **La convergence spatiale n’est pas obtenue** : d’autres maillages donnent −3,49 et −13,60 dB. La V5 assemblée n’a pas été simulée ; −40,26 dB n’est pas une performance garantie sur la carte réelle, et ce n’est pas un gain en dBi.

[Étude et limites CST](CST/ANTENNE_GEO010_REFERENCE/README.md) · [Projet CST à 868 MHz](CST/ANTENNE_GEO010_REFERENCE/modeles/Antenne_GEO010_868_PROVISOIRE.cst) · [Empreinte A1 intégrée](pot_fleur_v5_definitif/footprints/SmartPot_RF.pretty/CST_IFA_868MHz_GEO010_V5.kicad_mod) · [Livraison antenne seule](ANTENNE_KICAD/GEO010_868/README.md) · [Audit d’intégration](pot_fleur_v5_definitif/docs/Antenne_GEO010_868_V5.json).

## Energie et stockage : corrections encore necessaires

Panneau : **AK50X50** sur J10. Stockage externe : **CDA LIC0813Q3R8106**, **10 F / 3.8 V / 11 mWh**, plage d'utilisation **2.5 a 3.8 V**. J19.1 = GND ; J19.2 = VCC+ (VBAT_STORAGE). Le stockage est deporte ; le connecteur J19 au pas 2.54 mm n'est pas une empreinte de montage direct du LIC au pas 3.5 mm.

**Points bloquants avant utilisation du LIC :** la limite de charge actuelle est **4.014 V**, superieure a ses **3.8 V**, et la protection basse interne du BQ autour de **1.95 V** ne garantit pas sa limite de **2.5 V**. Il faut revoir charge, tolerances et protection basse. Les resistances de seuil n'ont pas ete changees par le renommage.

Les seuils VBAT_OK restent nominaux **3.521 / 3.821 V** ; la sortie buck vise **3.361 V**. Le pont **R10/R11 est supprime**, PA7 et VBAT_OK sont non raccordes : aucune veille/reprise du RAK n'est commandee par cette liaison. VOUT_EN reste reliee a VSTOR.

[Etat actuel du stockage](pot_fleur_v5_definitif/docs/Hysteresis_V5.md) · [Fiche CDA](https://en.cda-cap.com/wp-content/uploads/2025/08/EN_Bus_Elx_DS_4018_LIC_Series.pdf) · [Classeur TI SLUC484](references/TI_BQ25570/README.md).

## Marquages de la carte

Serigraphie **SmartPot V5 definitif**, **Maxime Barbe**, **FR4 0.8 mm**, boutons **RESET (SW2)** / **BOOT (SW1)**, signaux UART2/I2C/GPIO au dos, polarites du stockage et du panneau. Les cartouches des quatre feuilles portent le titre, la date du 14 decembre 2026 et la version.

## Pot et intégration mécanique

![Pot debout avec terre, plante et sonde STEMMA](Mecanique/Presentation/SmartPot_couleur.png)

Rendu coloré des maillages du pot et du décor, avec terre, plante et sonde **Adafruit STEMMA #4026** issue du schéma. Les éléments ajoutés sont illustratifs ; [fichiers et limites mécaniques](Mecanique/Presentation/README.md).

![Pot et carte V5 dans Shapr3D](Mecanique/Assemblage_V5/Pot_V5_oblique.png)

La copie native **Pot_fleur_V5_GEO010** a été créée dans Shapr3D le 14 décembre 2026 à partir du pot original, conservé. La V5 est centrée sous le pot, composants vers l’extérieur ; les anciennes cartes sont masquées. Ce placement est une proposition : fixations, hauteur du socle, dégagement des composants arrière et influence du pot sur l’antenne restent à valider.

[Vue du dessous](Mecanique/Assemblage_V5/Pot_V5_dessous.png) · [STEP V5 positionné](Mecanique/Assemblage_V5/SmartPot_V5_position_sous_pot.step) · [Placement et limites](Mecanique/Assemblage_V5/README.md) · [Pot 3MF](Mecanique/Pot_fleur/Pot_fleur.3mf) · [Détails mécaniques](Mecanique/README.md).

## Communication LoRaWAN et mesures — 16 décembre 2026

La chaîne **capteur AS7341 → RAK3172-E → LoRaWAN EU868 → TTN** fonctionne sur le montage de test. Les premiers messages ont été envoyés par commandes AT, puis par un sketch Arduino RUI3. Le capteur est lu en I²C ; une mesure Clear brute est transmise toutes les **60 secondes**, sur le **port 2**, en deux octets poids fort puis faible.

```mermaid
flowchart LR
    A[AS7341 • I²C] --> B[RAK3172-E • Arduino RUI3]
    B -->|LoRaWAN EU868| C[TTN • pot-fleur]
    C --> D[Décodage lumiere_brute]
    D -->|MQTT TLS| E[Node-RED]
    E --> F[InfluxDB • historique]
    F --> G[Grafana • courbes]
```

| Étape | État observé |
|---|---|
| Commandes AT et réception LoRaWAN dans TTN | **Validés sur le montage de test** |
| AS7341 : lecture et envoi toutes les minutes | **Réception observée dans TTN** |
| Variation avec l’éclairage / déplacement du capteur | **Vérifiée par l’utilisateur** |
| Décodage automatique | **Validé : `00 3C` → `lumiere_brute: 60`** |
| Node-RED, InfluxDB, Grafana | **Installés et démarrés sur le Mac** |
| Grafana → InfluxDB | **Connexion vérifiée** |
| TTN → Node-RED → InfluxDB | **Validé sur partage de connexion : mesure réelle 161 enregistrée le 16/12 à 10:45:04** |
| Courbes Grafana : lumière, RSSI, SNR | **Requêtes validées avec 7 mesures réelles par courbe** |
| Graphique Node-RED | **Affiché avec les valeurs réelles et l’historique de 3 h** |
| Veille logicielle | **Deuxième sketch compilé ; essai matériel à réaliser** |
| Consommation et autonomie solaire | **À mesurer** |

**La valeur décodée est un nombre de comptes du canal Clear, pas une mesure en lux.** La réception radio sur le montage de test ne valide pas les performances RF de la carte V5 ni sa portée.

[Sketch Arduino et câblage](Firmware/AS7341_TTN_Test/README.md) · [Code du capteur](Firmware/AS7341_TTN_Test/AS7341_TTN_Test.ino) · [Variante avec veille](Firmware/AS7341_TTN_Veille/README.md) · [Décodeur TTN](Firmware/AS7341_TTN_Test/decoder_ttn.js).

## Dashboard : lumière et qualité radio

Le dossier **[Dashboard/](Dashboard/README.md)** contient une installation reproductible avec Docker : flux Node-RED, base InfluxDB et dashboard Grafana provisionné. Grafana affiche la dernière mesure de lumière, son historique, le **RSSI** et le **SNR**. Un graphique est également disponible directement dans Node-RED : dernière valeur, heure de réception et historique des trois dernières heures, actualisés toutes les 15 secondes. Aucun jeu de données artificiel n’a été ajouté aux courbes.

```sh
cd Dashboard
python3 start.py
```

Docker Desktop doit être démarré. Ouvrir ensuite **[Grafana local](http://localhost:3000/d/smartpot-v5)** ; identifiant `maxime`, mot de passe généré dans le fichier local `Dashboard/.env`. Les liens localhost ne fonctionnent que sur la machine qui exécute les services. Le dossier contient les [instructions de connexion TTN](Dashboard/README.md#brancher-ttn).

**Validation du 16 décembre :** le partage de connexion a permis la connexion MQTT TLS. Une première mesure réelle de **161** a été enregistrée à **10:45:04 (heure de Paris)**. Le graphique Node-RED a ensuite affiché quatre points réels (**161, 153, 161, 161**). Les requêtes des trois courbes Grafana ont retourné sept mesures chacune ; dernières valeurs lors du contrôle : lumière **68 comptes**, RSSI **−114 dBm**, SNR **−5,3 dB**. Ces résultats décrivent le montage de test et les conditions du moment.

[Ouvrir le graphique Node-RED local](http://localhost:1880/dashboard/lumiere) · [Rapport de validation](Dashboard/VALIDATION_2026-12-16.md). La clé TTN de lecture et les secrets locaux sont exclus du dépôt ; chaque nouveau clone doit configurer son propre accès. **Suite : veille, consommation et validation de l’alimentation.**

## Reprendre la V5

1. Cloner le dépôt ou récupérer les changements sans écraser ses modifications locales.
2. Ouvrir **`pot_fleur_v5_definitif/pot_fleur.kicad_pro`** dans KiCad.
3. Pour CST, utiliser `Antenne_GEO010_868_PROVISOIRE.cst` avec son dossier compagnon ; lire les limites de convergence avant d’interpréter les résultats.
4. Suivre la [liste de validation](docs/ETAT_DU_PROJET.md) avant fabrication.

Les anciennes cartes, études d’antennes, exports et sauvegardes sont conservés dans **[old/](old/README.md)**. [Références pédagogiques](references/EDU_RAK_2026/README.md) · [Crédits et origine](CREDITS.md).

# SmartPot V5 definitif

Version active de Maxime Barbe, mise a jour le **14 decembre 2026**. Ouvrir `pot_fleur.kicad_pro`. Le nom « definitif » identifie cette revision ; il ne signifie pas que les validations d'alimentation, RF et de fabrication sont terminees.

## Etat du schema et du PCB

- Carte **30 x 60 x 0.8 mm**, **4 couches**, **50 empreintes**, deux trous de fixation de 3 mm et connecteurs lateraux.
- RAK3172 (U1), BQ25570 (U3), SHT40 (U4) et sonde de terre I2C externe via J7.
- **R10/R11 retires**, pistes et deux vias signal correspondants supprimes. **U1.13 PA7 et U3.13 VBAT_OK non raccordes**, sans connexion directe de remplacement.
- Panneau **AK50X50** sur J10 ; pastilles pour soudure directe. J5/J6 restent des acces serie a fermer par liaison ou instrument approprie.
- Cartouches : titres des quatre feuilles, **V5 definitif**, **2026-12-14**, **Maxime Barbe**.
- Serigraphie : nom/version, auteur, **FR4 0.8 mm**, signaux des connecteurs au dos, **RESET (SW2)** / **BOOT (SW1)**, **GND / VCC+** a J19. Les inscriptions de J10 sont descendues sous les pastilles.

L'epaisseur nominale de carte est 0.8 mm, cuivre inclus ; l'empilage enregistre totalise 0.66 mm de dielectrique FR4 et 0.14 mm de cuivre. Il reste provisoire, a confirmer par le fabricant.

## Stockage LIC : deux incompatibilites electriques restantes

**CDA LIC0813Q3R8106 : 10 F, 3.8 V, 11 mWh ; plage 2.5-3.8 V ; corps D8 x 13 mm.** Fiche fabricant : [serie LIC](https://en.cda-cap.com/wp-content/uploads/2025/08/EN_Bus_Elx_DS_4018_LIC_Series.pdf). ESR AC 600 mOhm, DC 900 mOhm, fuite indiquee 1 uA apres 72 h dans cette edition. Le LIC reste externe sur **J19 : 1 = GND ; 2 = VCC+ / VBAT_STORAGE**, distinct de PWR. Pas du LIC : 3.5 mm ; pas du connecteur : 2.54 mm.

| Reglage | Resistances | Valeur nominale |
|---|---|---:|
| Seuil bas VBAT_OK | ROK1 4.12 MOhm / ROK2 7.87 MOhm | 3.521 V |
| Seuil haut VBAT_OK | Ajout ROK3 1.02 MOhm au calcul | 3.821 V |
| Limite de charge | ROV1 5.62 MOhm / ROV2 6.81 MOhm | 4.014 V |
| Sortie PWR | ROUT1 4.64 MOhm / ROUT2 8.25 MOhm | 3.361 V |

**Ne pas utiliser ce LIC avec les reglages actuels sans correction :** 4.014 V depasse 3.8 V ; la protection UV interne BQ autour de 1.95 V ne protege pas la limite basse de 2.5 V. Le seuil haut 3.821 V est egalement au-dessus de 3.8 V, mais la sortie VBAT_OK est actuellement deconnectee. Charge, tolerances et coupure basse sont a revoir. C22 et les resistances optionnelles B1 restent DNP.

[Details et historique du cycle](docs/Hysteresis_V5.md). Aucune veille/reprise du RAK par VBAT_OK n'est disponible apres retrait du pont ; VOUT_EN reste reliee a VSTOR.

## Antenne et RF

A1 utilise **SmartPot_RF:CST_IFA_868MHz_GEO010_V5**, antenne imprimee IFA visant 868 MHz. Sa geometrie est conservee pendant cette revision. La ligne RF comporte six segments sur F.Cu, sans via signal, **15.24 mm hors composants**, largeur **0.229278 mm**. R4/R6 restent 0 Ohm ; C6/L1/J3 restent DNP ; passifs RF en 0603.

Le calcul KiCad a 50 Ohm utilise FR4 er=4.3, tan(delta)=0.02, cuivre 35 um et distance F.Cu/In1.GND de 0.127 mm. **Empilage fabricant non confirme.** Le calcul s'applique a la portion uniforme, pas a tous les raccords et composants.

![Calcul KiCad](docs/Calcul_RF_KiCad_50ohm.png)

Le resultat **S11=-40.26 dB a 868 MHz** concerne l'antenne isolee sur 30 240 cellules. La convergence n'est pas demontree : controles a -3.49 et -13.60 dB. La carte assemblee n'est pas validee par ce resultat. Objectif a verifier : S11 <= -10 dB sur 868-868.6 MHz, puis mesure VNA.

[Etude CST et limites](../CST/ANTENNE_GEO010_REFERENCE/README.md) · [Audit d'integration](docs/Antenne_GEO010_868_V5.json).

## Controles et exports actuels

- [ERC](docs/ERC_V5.json) : 0 erreur / avertissement.
- [DRC et parite](docs/DRC_V5.json) : 0 violation, 0 connexion manquante, 0 ecart schema/PCB, apres remplissage des plans.
- [Schema PDF](docs/Schema_V5_definitif.pdf) · [Netlist](docs/netlist_V5.xml) · [Brochage](docs/Brochage_connecteurs_V5.csv).
- [Routage](docs/Routage_V5.svg) · [Vue sans plans](docs/Routage_V5_sans_plans.png) · [Dos](docs/Routage_V5_dos.png).
- [Serigraphie face](docs/Serigraphie_V5_face.png) · [Serigraphie dos](docs/Serigraphie_V5_dos.png).
- [STEP assemble](exports_3D/SmartPot_V5_assemblee.step) · [Dessus](exports_3D/V5_dessus.png) · [Dessous](exports_3D/V5_dessous.png).

Ces controles portent sur les regles KiCad ; ils ne suppriment pas les deux incompatibilites du LIC ni les validations RF restantes. Les assemblages mecaniques historiques peuvent contenir une ancienne carte. Aucun dossier fabricant n'est declare valide.

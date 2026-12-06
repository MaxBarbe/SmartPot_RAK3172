# V5 — ce qu’il reste à valider

État documentaire du 6 décembre 2026. La carte et l’antenne n’ont pas été modifiées pendant ce rangement. Les contrôles natifs KiCad du 2 décembre restent à zéro.

| Point | Déjà présent | À faire |
|---|---|---|
| Schéma et PCB | V5 quatre couches, 52 empreintes, repères, DRC/ERC à zéro | Revue finale enseignants et contrôle après toute nouvelle modification |
| Antenne | A1 GEO010, géométrie du calcul S11 −40,26 dB à 868 MHz | Démontrer la convergence du maillage ; valider sur la carte réelle avec la ligne RF, les plans et le pot |
| Bande RF | Courbes de l’antenne isolée, résultat non convergé | Vérifier S11 ≤ −10 dB sur 868–868,6 MHz après convergence ; mesure VNA sur prototype |
| Ligne RF | Largeur 0,229278 mm calculée pour un empilage provisoire | Confirmer l’empilage fabricant et recalculer la ligne à 50 Ω, transitions incluses |
| Supercondensateur | Connecteur J19, limite de charge nominale 4,014 V ; C22 DNP | Confirmer référence, capacité, tension admissible avec tolérances, ESR et fuite |
| Seuils et sortie | Bas/haut nominaux 3,521/3,821 V ; PWR ≈3,361 V | Confirmer leur adéquation au stockage et aux appels de courant réels ; les essais remplacent les seules valeurs calculées |
| Veille RAK | VBAT_OK vers PA7 via R10/R11 0603 au dos | Programmer la veille au niveau bas, réveil sur front montant et attente au démarrage ; tester le mode firmware retenu |
| Alimentation et autonomie | Récupérateur BQ25570 et panneau annoncé à 3,8 V | Mesures à vide/en charge du panneau, démarrage à stockage vide, alimentation pendant TX et bilan d’énergie |
| LoRaWAN | Module et interfaces de programmation | Tester liaison, émission/réception et consommation réelle |
| Mécanique | Pot 3MF/STL et STEP V5 avec R10/R11 | Vérifier jeux, fixation, dégagement des composants au dos et environnement RF |
| Fabrication | Sources contrôlées et modèles disponibles | Après validation : exports Gerber/perçage, nomenclature avec DNP, contrôle du dossier fabricant |

**Aucun fichier n’atteste aujourd’hui un S11 de −40 dB validé sur la V5 assemblée.** Le critère d’énergie temporel atteint dans CST ne suffit pas à démontrer la convergence spatiale.

[Projet V5](../pot_fleur_v5_provisoire/README.md) · [Étude GEO010](../CST/ANTENNE_GEO010_REFERENCE/README.md) · [Archives](../old/README.md).

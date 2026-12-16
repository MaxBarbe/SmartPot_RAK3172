# V5 definitif - validations restantes

État du 16 décembre 2026. La version active a ete renommee ; le mot definitif ne vaut pas validation pour fabrication.

| Point | Etat actuel | Travail restant |
|---|---|---|
| KiCad | 4 couches, 50 empreintes, cartouches et serigraphie completes ; ERC/DRC/parite a zero | Revue finale enseignants |
| Charge LIC | CDA LIC0813Q3R8106, 10 F, plage 2.5-3.8 V | **Corriger la limite actuelle 4.014 V et prendre en compte les tolerances** |
| Decharge LIC | UV interne BQ environ 1.95 V ; VBAT_OK et PA7 deconnectes | **Garantir l'arret de decharge avant 2.5 V** |
| Veille RAK | Deuxième sketch avec timer 60 s et veille interne capteur compilé ; pont R10/R11 supprimé, VOUT_EN sur VSTOR | Téléverser la variante veille, vérifier les envois et mesurer le courant ; protection basse du LIC à traiter séparément |
| Panneau | AK50X50, branche sur J10 | Fiche electrique, mesures en charge et bilan d'energie |
| RF | IFA GEO010 ; calcul isole -40.26 dB non converge | Convergence, bande 868-868.6 MHz a -10 dB, carte complete et mesure VNA |
| Ligne 50 Ohm | Largeur 0.229278 mm sur empilage provisoire | Confirmation fabricant et transitions |
| LoRaWAN | Commandes AT, envoi AS7341 toutes les 60 s et décodage TTN validés sur le montage de test RAK3172-E | Essais sur carte V5 et consommation |
| Dashboard | TTN MQTT connecté sur partage de connexion ; mesures réelles stockées ; graphique Node-RED affiché et trois courbes Grafana interrogées avec succès | Vérifier le fonctionnement prolongé et conserver un accès réseau autorisant MQTT TLS |
| Mecanique | Exports carte actualises, pot historique | Fixations, cables, eau, jeux et influence RF |
| Fabrication | Sources disponibles | Apres corrections/validation : Gerber, percages, BOM et revue fabricant |

[Projet actif](../pot_fleur_v5_definitif/README.md) · [Etude antenne](../CST/ANTENNE_GEO010_REFERENCE/README.md).

[Code du test capteur](../Firmware/AS7341_TTN_Test/README.md) · [Installation du dashboard](../Dashboard/README.md).

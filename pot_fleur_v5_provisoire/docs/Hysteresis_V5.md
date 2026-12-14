# V5 - etat au 14 decembre 2026

Le pont R10=120 kOhm / R11=470 kOhm est supprime du schema et du PCB, ainsi que ses pistes et ses deux vias signal. PA7 (U1.13) et VBAT_OK (U3.13) sont non raccordes, avec marqueurs NC. Aucune liaison directe ne remplace le pont. Le firmware ne peut donc plus utiliser cette liaison pour la veille/reprise.

Les resistances ROK restent 4.12 / 7.87 / 1.02 MOhm : seuils theoriques 3.521 / 3.821 V, sans action sur le RAK puisque VBAT_OK est deconnecte. VOUT_EN reste relie a VSTOR.

## Stockage identifie et incompatibilites a corriger

CDA LIC0813Q3R8106, 10 F, 3.8 V, energie indiquee 11 mWh, plage 2.5-3.8 V. Corps D8 x 13 mm, pas radial 3.5 mm. Le montage actuel utilise un stockage deporte via J19 au pas 2.54 mm : ne pas confondre ce connecteur avec une empreinte de montage direct du LIC. J19.1 = GND ; J19.2 = VCC+ (reseau VBAT_STORAGE), different de PWR regule.

La limite de charge calculee avec ROV1=5.62 MOhm et ROV2=6.81 MOhm est 4.014 V : elle depasse 3.8 V. Le seuil haut VBAT_OK de 3.821 V depasse aussi cette valeur, bien que la sortie soit maintenant inutilisee. Le seuil UV interne BQ d'environ 1.95 V n'assure pas la limite basse LIC de 2.5 V. Il faut revoir charge, tolerances et protection basse avant utilisation du LIC. Aucun nouveau reglage ni circuit de protection n'est declare valide par la presente revision.

Fiche fabricant : https://en.cda-cap.com/wp-content/uploads/2025/08/EN_Bus_Elx_DS_4018_LIC_Series.pdf
Fiche BQ25570 : https://www.ti.com/lit/ds/symlink/bq25570.pdf

Le cycle ancien est conserve uniquement dans Hysteresis_V5_historique_2026-12-02.md.

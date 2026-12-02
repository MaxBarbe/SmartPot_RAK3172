# Calculateur officiel Texas Instruments BQ25505/BQ25570

Source : https://www.ti.com/tool/download/SLUC484
Téléchargement officiel : https://dr-download.ti.com/design-tools-simulation/calculation-tool/MD-EgyVTlhPJz/01.00.00.00/sluc484.zip
Récupéré le 2 décembre 2026. Classeur original non modifié, archive conservée. Ce fichier vient de TI, pas du dépôt de Diana : aucun Excel n’a été trouvé dans les références locales du dépôt enseignant ni dans la liste des fichiers du dépôt SmartPot actualisé.

Il calcule les résistances à partir des seuils choisis : VBAT_OK, VBAT_OK_HYST, VBAT_OV et VOUT. Il ne détermine pas automatiquement la tension admissible du supercondensateur.

La V5 utilise provisoirement : 3,521 V (bas), 3,821 V (haut), 4,014 V (limite charge), 3,361 V (sortie). Les valeurs et leur calcul sont documentés dans ../../pot_fleur_v5_provisoire/docs/Hysteresis_V5.md. Ces résultats proviennent des équations TI et de la netlist, pas d’une exécution de ce classeur.

Le panneau a été annoncé mesuré à 3,8 V ; mesure à vide ou sous charge non précisée. La référence, la capacité en F, la tension admissible, l’ESR et la fuite du supercondensateur ne sont pas confirmées. Ne pas déduire une limite de charge de 4 V de la seule mesure du panneau. La V5 reste provisoire jusqu’à validation de ces paramètres et essais de veille/réveil.

SHA256 du classeur : 50a0d8d906676f63bc0587c89df2106739d733288a928fa25fc3e6f464a178b7

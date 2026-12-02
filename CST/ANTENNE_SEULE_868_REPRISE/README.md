# Antenne seule 868 MHz — reprise et livraison KiCad

Étude reprise le 2 décembre 2026. La recherche est **arrêtée à la demande de l’utilisateur** ; le meilleur essai observé est conservé pour préparer son import dans KiCad.

**Candidat retenu : −26,648 dB à 868 MHz, sous 50 Ω, non convergé.** Le contrôle plus fin de la même géométrie donnait −17,873 dB. Aucun résultat −30 ou −40 dB n’est validé. Le minimum de la courbe de recherche, −28,089 dB à 867,6 MHz, ne remplace pas le résultat à 868 MHz.

Le [modèle CST du candidat retenu](../ANTENNE_SEULE_868_M30/modeles/Antenne_seule_candidat_non_valide.cst), son dossier compagnon, ses courbes et ses journaux restent dans l’étude précédente. Le présent dossier contient les nouveaux contrôles et **l’empreinte de l’antenne seule** pour KiCad. Aucune carte KiCad existante n’a été modifiée.

## Nouveaux contrôles effectués

| Contrôle | Résultat à 868 MHz | Conclusion |
| --- | ---: | --- |
| Cuivre surfacique opaque avec pertes, port surfacique de 1 mm sur les bords physiques | −23,444 dB, 19 832 tétraèdres | Dernier écart d’adaptation 0,11343 : non convergé |
| Même modèle, ordre 3 | Pas de calcul terminé | Limite native 8 889 tétraèdres pour cet ordre atteinte |
| Temporel sur 60 840 cellules | −3,966 dB | Énergie résiduelle −70 dB atteinte, mais résolution spatiale insuffisante |
| Raffinement temporel demandé | Pas de nouveau solveur lancé | La grille obtenue ne satisfait toujours pas la résolution demandée |

Le contrôle temporel a terminé sur le critère d’énergie, mais l’audit de son fichier `Model.msh` retrouve seulement une cellule dans les 0,8 mm du substrat et moins de trois cellules dans la largeur des brins. **Il est exclu de la validation de l’antenne.** Les paramètres demandés au mailleur ne suffisent pas à certifier la grille effectivement obtenue. La tentative de correction ne démontre pas une meilleure résolution.

Le modèle surfacique est une nouvelle approximation : il supprime l’épaisseur géométrique de 35 µm, conserve la conductivité du cuivre et utilise une frontière opaque avec pertes. Le port est également différent du port linéique de l’ancien candidat. Les différences de S11 entre ces modèles ne doivent donc pas être présentées comme un gain dû à la seule géométrie de l’antenne.

Les exports natifs, états et journaux sont dans `essais/` ; `bilan_reprise.json` récapitule ces contrôles. Les scripts sont conservés pour une reprise technique, mais **ils n’ont pas produit de modèle convergé**. Aucun autre calcul n’est lancé après la demande d’arrêt.

## Fichier à importer dans KiCad

Télécharger et extraire **[Antenne_868_pour_KiCad.zip](Antenne_868_pour_KiCad.zip)**. Il contient :

- `SmartPot_Antenne.pretty/IFA_868_CANDIDAT_NON_VALIDE.kicad_mod` : cuivre de l’antenne et points RF/GND ;
- `IMPORT_KICAD.md` : positionnement, brochage et zone à réserver ;
- `geometrie_et_brochage.json` et `verification_export_KiCad.json` : dimensions, provenance et contrôles ;
- les courbes et données du meilleur essai, explicitement non validé.

Le nom `CANDIDAT_NON_VALIDE` signale le statut RF. Les contrôles automatisés vérifient la syntaxe S-expression et l’égalité du cuivre avec la géométrie CST retenue, en présence du plan de masse de référence. L’écart d’aire est inférieur à 10⁻⁸ mm². Le port n’a pas été dessiné comme une piste de cuivre. **L’ouverture et le DRC dans KiCad n’ont pas pu être testés ici, KiCad n’étant pas installé.**

L’import ultérieur changera le contexte électromagnétique : le routage d’alimentation, les plans internes, les composants et le support réel doivent être repris dans une simulation ou une mesure avant de considérer la carte comme adaptée à 868 MHz. L’empreinte seule ne conserve pas automatiquement le S11 du modèle isolé.

Référence de format : [documentation officielle des empreintes KiCad](https://dev-docs.kicad.org/en/file-formats/sexpr-footprint/) et [zones d’exclusion / groupes net-tie](https://dev-docs.kicad.org/en/file-formats/sexpr-intro/). Les calculs RF cités proviennent des exports CST locaux, pas de ces documents.

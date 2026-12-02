# GEO010 : référence choisie et variante calculée à 868 MHz

La version `geo_010_p5` choisie dans la capture a été sauvegardée avec ses paramètres et résultats actuels, puis son radiateur a été allongé pour déplacer le creux vers 868 MHz. Aucun nouveau calcul de la carte électronique complète n’est présenté ici.

**Le modèle de travail donne −40,26 dB à 868 MHz. La convergence spatiale échoue : cette valeur reste provisoire et ne constitue pas une performance RF validée.**

## Deux fichiers CST distincts

- `modeles/Antenne_GEO010_REFERENCE.cst` : copie de la version sélectionnée, calcul temporel de 30 240 cellules. Minimum natif échantillonné −41,63 dB à 873,700 MHz ; environ −8,98 dB à 868 MHz. La capture fournie affiche un marqueur légèrement différent, vers 873,696 MHz / −41,52 dB.
- **`modeles/Antenne_GEO010_868_PROVISOIRE.cst`** : variante de travail à 868 MHz, avec un marqueur à 0,868 GHz. S11 à 868 MHz = **−40,263 dB**, calculé depuis les échantillons complexes natifs. Minimum échantillonné −40,370 dB à 867,950 MHz. Garder son dossier compagnon du même nom à côté du fichier.

Le fichier GEO010 d’origine et la géométrie GEO012 précédente sont conservés séparément. Le suffixe historique `p5` ne désigne pas le solveur courant : la version sélectionnée et l’accord présent utilisent le **solveur temporel**.

## Modification géométrique

| Paramètre | GEO010 sélectionnée | Variante 868 MHz |
| --- | ---: | ---: |
| Centre d’alimentation X | 52,668427 mm | 52,668427 mm |
| Longueur / largeur de la piste d’alimentation | 7 / 1 mm | 7 / 1 mm |
| `tip_trim` | 4,766172 mm | 3,636176 mm |
| Longueur de l’extrémité ouverte | 9,285374 mm | 10,415370 mm |

L’extrémité ouverte est donc allongée de **1,129996 mm**. L’impédance de référence reste 50 Ω. Le port de simulation est conservé avec le raccord physique de la version sélectionnée. Support FR4 30 × 60 × 0,8 mm, masse de référence 30 × 49,5 mm ; εr = 4,3 et tanδ = 0,02 provisoires, cuivre 35 µm à conductivité finie.

Le calcul de travail couvre 700–1 000 MHz, avec 6 001 échantillons de sortie et un critère d’énergie résiduelle de −80 dB atteint. Le résultat à exactement 868 MHz est obtenu par interpolation des échantillons complexes natifs voisins, dont l’un est à 867,99997 MHz. La valeur native dB de ce voisin est −40,263793 dB. Le contrôle à −70 dB donnait −40,140 dB ; l’écart complexe entre −70 et −80 dB est 0,000149.

## Contrôle de maillage : résultat non validé

| Même géométrie, contrôle | Cellules | S11 à 868 MHz |
| --- | ---: | ---: |
| Maillage GEO010 de travail, extinction −80 dB | 30 240 | **−40,26 dB** |
| Rapport de maillage 15, extinction −70 dB | 40 635 | −3,49 dB |
| Autre maillage avec raffinement demandé, extinction −70 dB | 54 810 | −13,60 dB |

Ces différences sont trop grandes pour confirmer le creux de −40 dB comme propriété de l’antenne physique. L’audit du maillage natif retrouve encore une seule cellule dans l’épaisseur du substrat. Les points de raffinement demandés ne constituent pas une preuve de résolution effective. **L’accord montré est celui du modèle de travail choisi ; il ne valide ni −40 dB sur l’antenne réelle ni la carte après intégration.**

![Déplacement du creux, non convergé](figures/accord_868_avant_apres.png)

![Contrôles de maillage](figures/controle_maillages.png)

## Empreinte KiCad correspondante

L’empreinte de cette variante est [IFA_GEO010_868_PROVISOIRE.kicad_mod](../../ANTENNE_KICAD/GEO010_868/SmartPot_GEO010_868.pretty/IFA_GEO010_868_PROVISOIRE.kicad_mod). L’archive [ANTENNE_GEO010_868_KICAD.zip](ANTENNE_GEO010_868_KICAD.zip) contient la bibliothèque `.pretty`, le guide d’import et les données de calcul. **1 = RF ; 2 = GND**, avec court-circuit IFA intentionnel déclaré comme net-tie. Le port CST n’est pas exporté comme une piste de cuivre.

La géométrie et la syntaxe S-expression sont contrôlées par script. L’import natif et le DRC KiCad n’ont pas été exécutés ici. La géométrie est destinée à l’examen et aux essais ; le routage RF réel, les plans, les composants et l’environnement modifieront le résultat.

`bilan_accord868.json` conserve les résultats et le statut de validation ; `accord868/essais/` contient paramètres, exports et journaux de chaque essai. Les projets intermédiaires et caches locaux sont exclus du Git. `run_accord_td.ps1` et `analyse_accord.py` permettent la reproduction avec des noms d’essais neufs ; aucun MATLAB n’est utilisé. Les scripts d’export KiCad lisent les paramètres du projet CST sauvegardé correspondant.


## Captures natives publiées dans la présentation

![Marqueur CST à 868 MHz](captures/CST_S11_868_natif.png)

Export direct CST : marqueur à 0,868 GHz / −40,26316 dB, sur 30 240 cellules. Ce calcul reste non convergé spatialement comme détaillé plus haut.

![Géométrie CST retenue](captures/CST_antenne_geometrie_recadree.png)

[Image géométrique native complète](captures/CST_antenne_geometrie_original.png) · [Recadrage sans modification des pixels](captures/recadrage.json).

Cette géométrie est intégrée comme choix A1 dans la [V5 KiCad](../../pot_fleur_v5_provisoire/README.md). Le choix est fixé ; la validation RF de la carte reste à faire.

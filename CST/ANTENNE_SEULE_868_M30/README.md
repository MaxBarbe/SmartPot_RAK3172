# Antenne seule à 868 MHz — recherche du meilleur S11

Étude du 2 décembre 2026, après récupération de `main` au commit `cb918a1`. Demande finale : travailler sur l’antenne seule et chercher le meilleur S11 à 868 MHz, avec −30 dB comme première cible puis −40 dB ou mieux si possible, sous 50 Ω.

**L’objectif n’est pas atteint ni validé.** Dix-huit essais géométriques ont été calculés dans CST, puis des contrôles de maillage, de port et un balayage ont été réalisés. Le meilleur essai de recherche donne **−26,648 dB à 868 MHz**, mais son résultat change sur le maillage plus fin. Il ne faut donc pas retenir −26,648 dB comme performance fiable de l’antenne.

| Même géométrie, même port linéique | Tétraèdres | S11 à 868 MHz |
| --- | ---: | ---: |
| 4 passes | 9 870 | −23,758 dB |
| 5 passes | 14 161 | −26,648 dB |
| 6 passes | 19 947 | −17,873 dB |
| 7 passes demandées | Refus du raffinement suivant | Pas de résultat terminé |

Le raffinement supplémentaire est refusé par CST Learning Edition : **20 000 tétraèdres autorisés**. Preuve : `essais/controle_p7/journal_CST.log`. Les écarts complexes entre les maillages successifs sont 0,01861 et 0,14401 : la convergence n’est pas démontrée. Chercher un creux de −40 dB en ajustant cette erreur numérique donnerait un résultat trompeur. Il faut d’abord poursuivre le raffinement avec une licence adaptée ou établir un autre modèle convergé.

Le port surfacique de largeur 0,6 mm, recommandé par l’avertissement du solveur, a également été essayé aux mêmes contacts : −15,465 dB après cinq passes, avec un écart d’adaptation encore élevé. Il s’agit d’un changement de modèle d’excitation, pas d’un gain d’antenne. Le profil de maillage planaire CST a aussi été testé. Aucun de ces essais ne valide −30 ou −40 dB.

## Projet à reprendre

Ouvrir `modeles/Antenne_seule_candidat_non_valide.cst`, en gardant son dossier compagnon du même nom à côté. Il contient le meilleur essai géométrique de la recherche et son point S11 natif ; son nom signale son absence de validation. Le fichier `modeles/Antenne_seule_868_reference.cst` sert de base reproductible.

La courbe du candidat est disponible dans `figures/S11_candidat.png`, avec les exports complexes, CSV et Touchstone. Sur ce maillage non convergé, son minimum échantillonné vaut −28,089 dB à **867,6 MHz** ; ce minimum ne remplace pas l’exigence à **868 MHz**. Le balayage 800–940 MHz comprend 1 401 points de sortie, issus du balayage interpolé natif CST, avec un calcul explicite à 868 MHz. Ce ne sont pas 1 401 résolutions EM indépendantes.

Les journaux, exports S11 et états de chaque essai sont conservés dans `essais/`. Les projets intermédiaires et caches locaux sont exclus du Git ; les deux projets utiles de `modeles/` sont conservés. Le bilan numérique et les écarts de maillage sont dans `bilan_etude.json`.

## Géométrie et excitation

Le radiateur IFA est repris de l’antenne V5, puis sa position d’alimentation et son extrémité ouverte varient. **Le routage et les composants de la carte KiCad ne sont pas modélisés et les sources KiCad n’ont pas été modifiées.** Le modèle conserve seulement le radiateur, un support FR4 30 × 60 × 0,8 mm et une masse de référence de 30 × 49,5 mm. La masse fait partie du système rayonnant : ce modèle isolé ne prédit pas le comportement dans une carte assemblée.

Cuivre 35 µm, conductivité 5,8 × 10⁷ S/m ; FR4 provisoire εr = 4,3 et tanδ = 0,02. Solveur fréquentiel tétraédrique d’ordre 2, résidu demandé 10⁻⁶, frontières ouvertes. Le vernis, le boîtier et le pot ne sont pas caractérisés. Aucun rendement de rayonnement n’est validé ici : un S11 plus profond ne suffit pas à démontrer une meilleure portée.

Paramètres du candidat :

- `feed_x = 52.351151 mm`, soit 2,351151 mm depuis le bord gauche du support ; la piste physique et son excitation se déplacent ensemble.
- Piste d’alimentation : largeur 1 mm, longueur 7 mm, raccordée au brin supérieur.
- `tip_trim = 4.753695 mm` : raccourcissement de l’extrémité ouverte, dont la longueur restante est 9,297851 mm.
- Port linéique 50 Ω entre **(52,351151 ; −58,3 ; 0,035) mm** sur la piste et **(52,351151 ; −60,75 ; 0,035) mm** sur la masse. Le trait rouge dans `figures/geometrie_et_port.png` est l’excitation ; ce n’est pas une piste à ajouter.
- La branche de court-circuit intentionnelle de l’IFA à gauche reste raccordée à la masse.

## Reproduction et suite de l’étude

Sans MATLAB. Le modèle natif fourni se rouvre dans l’édition CST compatible. Si l’échange entre éditions est refusé, reconstruire avec le script natif et un nouveau dossier de sortie depuis un terminal autorisé à exécuter des scripts locaux :

```powershell
.\build_antenna.ps1 -OutputDirectory .\nouvelle_reference
```

Pour refaire un essai à partir de la référence livrée, utiliser un nom d’essai neuf :

```powershell
.\run_antenna.ps1 -FeedX 52.351151 -TipTrim 4.753695 -Passes 5 -Label reprise_01
```

Si la référence a été reconstruite dans un autre dossier, ajouter `-ReferenceProject .\nouvelle_reference\Antenne_seule_868_reference.cst` au lancement de l’essai.

`-FacePort` sélectionne le port surfacique de 0,6 mm ; `-PlanarMesh` applique le profil planaire ; `-Sweep` ajoute le balayage interpolé 800–940 MHz. Les variantes d’excitation doivent être identifiées et comparées séparément. Ne pas modifier l’impédance de normalisation pour obtenir artificiellement le seuil demandé.

`optimise_antenna.py` pilote de vrais calculs CST successifs de géométrie, via PowerShell et COM. Python standard suffit pour la recherche ; Matplotlib est nécessaire seulement à `analyse_etude.py` pour les figures. L’optimiseur conserve tous les points et ne prétend pas démontrer un optimum global. Sa recherche initiale s’est arrêtée quand les essais locaux supplémentaires n’amélioraient plus l’objectif ; il faut stabiliser le maillage avant de continuer la minimisation.

La suite utile est : résoudre la convergence de l’antenne et du port, reprendre l’optimisation à 868 MHz, puis contrôler la bande, le rendement et la sensibilité aux dimensions et au FR4. **Aucune valeur −30 ou −40 dB n’est annoncée comme atteinte dans cette livraison.**

Référence de méthode : [solveurs électromagnétiques CST, Dassault Systèmes](https://www.3ds.com/products/simulia/cst-studio-suite/electromagnetic-simulation-solvers). Les réglages de port surfacique et de maillage planaire ont été repris des macros officielles livrées avec le CST installé. Les résultats chiffrés ci-dessus proviennent uniquement des journaux et exports locaux.

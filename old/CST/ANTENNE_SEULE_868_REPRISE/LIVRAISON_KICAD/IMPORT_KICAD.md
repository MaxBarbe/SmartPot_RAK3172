# Import de l’antenne candidate dans KiCad

**Statut : géométrie prête à examiner dans KiCad ; adaptation RF non validée.** Meilleur essai observé : −26,648 dB à 868 MHz sur un maillage non convergé. Aucun −30 ou −40 dB validé. L’empreinte reprend ce candidat à la demande de conserver le meilleur résultat obtenu.

## Ajouter la bibliothèque

1. Extraire entièrement l’archive et conserver le dossier `SmartPot_Antenne.pretty`.
2. Dans KiCad, ouvrir le gestionnaire de bibliothèques d’empreintes et ajouter ce dossier comme bibliothèque KiCad, nommée `SmartPot_Antenne`.
3. Examiner l’empreinte `IFA_868_CANDIDAT_NON_VALIDE` dans l’éditeur d’empreintes.
4. L’affecter au symbole d’antenne à deux broches du projet : **1 = RF**, **2 = GND**.
5. Placer l’antenne en F.Cu, sans miroir, puis vérifier les zones d’exclusion et le DRC après raccordement et remplissage des plans.

Le groupe `net_tie_pad_groups "1,2"` conserve le court-circuit **intentionnel** de l’IFA entre le radiateur et la masse. Ne pas supprimer sa branche de gauche. Les rectangles de cuivre portent plusieurs fois le numéro 1 parce qu’ils forment le radiateur ; la pastille 2 est le raccord de masse. Aucune ouverture de pâte à braser n’est dessinée pour ces cuivres imprimés.

## Positionner la géométrie

L’origine de l’empreinte est l’extrémité basse de la piste d’alimentation RF : **(0 ; 0) mm** dans son repère local. Les axes suivent KiCad : X vers la droite, Y vers le bas.

Pour retrouver la position étudiée sur un support dont le coin supérieur gauche est (50 ; 50) mm :

- position de l’empreinte : **X = 52,351151 mm ; Y = 58,4 mm ; rotation = 0°** ;
- contact RF : extrémité de la piste de 1 mm de large à l’origine ;
- centre du raccord GND : **(−1,327956 ; 2,65) mm** dans le repère local ;
- début du plan de masse de référence : **Y local = +2,1 mm**, indiqué sur `Dwgs.User` ;
- support de référence : 30 × 60 mm, épaisseur FR4 0,8 mm ; plan de masse de référence : 30 × 49,5 mm.

Pour un autre coin supérieur gauche `(X0 ; Y0)`, placer l’origine à `(X0 + 2,351151 ; Y0 + 8,4)` mm. Une autre largeur ou longueur du plan de masse change l’antenne et nécessite une nouvelle étude.

## Réserver le cuivre et raccorder la RF

Les zones d’exclusion intégrées concernent **F.Cu, In1.Cu, In2.Cu et B.Cu**, comme le projet quatre couches. Elles empêchent les plans sous la zone rayonnante. Une ouverture de 1,3 mm permet l’approche d’une piste RF jusqu’au contact 1 ; le cuivre des plans reste exclu dans cette ouverture. Vérifier l’application de ces règles aux couches réellement configurées dans le PCB.

Relier la ligne RF au contact 1 et le contact 2 au plan GND. Le réseau d’adaptation et la ligne RF de la carte ne sont pas inclus dans cette empreinte. Leur largeur, leur référence de masse et leur raccordement doivent être étudiés avec l’empilage réel.

**Le port CST n’est pas une piste à fabriquer : ne pas ajouter de cuivre entre la sortie RF et la masse au droit du gap d’alimentation.** L’empreinte ne contient aucun pont de cuivre à cet endroit. La liaison de masse intentionnelle se fait par la branche IFA à gauche.

Le cuivre de ce candidat correspond au radiateur raccourci de 4,753695 mm à son extrémité ouverte, avec une piste d’alimentation de 1 × 7 mm. Le fichier ne contient pas de plan de masse couvrant la carte : le plan doit être créé et raccordé dans le PCB suivant le contexte du projet.

## Portée de la vérification

La syntaxe du fichier et sa géométrie ont été contrôlées par script. La réunion du cuivre de l’empreinte et du plan de référence reproduit le modèle CST retenu, à l’erreur numérique près. **L’import natif et le DRC KiCad restent à passer.**

Le S11 du candidat n’est pas convergé et la géométrie importée ne valide pas la carte assemblée. Le FR4 de calcul (εr 4,3 ; tanδ 0,02), le vernis, l’environnement et le raccord RF réel doivent être caractérisés. Après intégration, reprendre le modèle EM ou mesurer le prototype au VNA.

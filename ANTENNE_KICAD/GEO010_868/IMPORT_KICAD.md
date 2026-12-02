# Importer la variante GEO010 calculée à 868 MHz

Fichier : `SmartPot_GEO010_868.pretty/IFA_GEO010_868_PROVISOIRE.kicad_mod`.

**Statut RF : non validé en convergence.** Le maillage de travail donne −40,26 dB à 868 MHz, mais les contrôles de maillage donnent −3,49 et −13,60 dB. Ne pas considérer le fichier comme une antenne réelle garantie à −40 dB.

1. Extraire entièrement l’archive.
2. Ajouter le dossier `SmartPot_GEO010_868.pretty` dans le gestionnaire de bibliothèques d’empreintes KiCad.
3. Affecter `SmartPot_GEO010_868:IFA_GEO010_868_PROVISOIRE` au symbole d’antenne à deux broches.
4. Relier **1 à RF** et **2 à GND**. La branche IFA à gauche est intentionnellement en court-circuit avec la masse ; conserver le groupe net-tie `1,2`.
5. Vérifier visuellement les règles d’exclusion, raccorder la RF, remplir les plans puis passer le DRC.

L’origine se situe à l’extrémité basse de l’alimentation RF ; axes KiCad X vers la droite et Y vers le bas. Pour retrouver la géométrie étudiée sur un support dont le coin supérieur gauche est (50 ; 50) mm, placer l’empreinte à **(52,668427 ; 58,4) mm**, rotation 0°, en F.Cu, sans miroir. Pour un coin `(X0 ; Y0)`, utiliser `(X0 + 2,668427 ; Y0 + 8,4)` mm.

Le centre du contact GND est à **(−1,645232 ; 2,65) mm** dans le repère local. La limite du plan de masse de référence est à Y local = +2,1 mm. Le modèle isolé utilisait un support 30 × 60 × 0,8 mm et une masse de 30 × 49,5 mm ; l’empreinte ne crée pas ce plan dans la carte.

Les exclusions de cuivre concernent F.Cu, In1.Cu, In2.Cu et B.Cu. Une ouverture de 1,3 mm laisse approcher une ligne RF jusqu’au contact 1. Les plans restent exclus sous le radiateur et dans cette ouverture. Aucun cuivre représentant le port CST n’est ajouté entre RF et masse au droit du gap d’alimentation. La piste d’alimentation de l’antenne mesure 1 × 7 mm ; l’extrémité ouverte mesure 10,415370 mm.

L’import et le DRC natifs n’ont pas été testés ici, KiCad n’étant pas installé. La syntaxe et la géométrie ont été contrôlées par script. Le raccord de la ligne RF, les plans internes, le FR4, le vernis et le boîtier doivent être pris en compte pour une nouvelle simulation ou une mesure après intégration.

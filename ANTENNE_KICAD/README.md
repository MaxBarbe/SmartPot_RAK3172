# Antenne pour KiCad

Le fichier d’empreinte à utiliser est **[IFA_868_CANDIDAT_NON_VALIDE.kicad_mod](SmartPot_Antenne.pretty/IFA_868_CANDIDAT_NON_VALIDE.kicad_mod)**. Ajouter le dossier `SmartPot_Antenne.pretty` aux bibliothèques d’empreintes KiCad, puis affecter l’empreinte au symbole d’antenne à deux broches.

**1 = RF ; 2 = GND.** Le court-circuit de la branche IFA à gauche est intentionnel et déclaré comme net-tie. Le port de simulation CST n’est pas une piste à ajouter.

Cette géométrie correspond à l’essai fréquentiel `geo_012_p5` : −26,648 dB à 868 MHz sur son maillage de recherche. Le résultat n’est pas convergé ; le contrôle plus fin donnait −17,873 dB. Aucun −30 / −40 dB validé. L’import natif et le DRC KiCad restent à vérifier.

[Guide de positionnement et d’import](IMPORT_KICAD.md) · [Étude et archive complète](../CST/ANTENNE_SEULE_868_REPRISE/README.md).

![Aperçu de la géométrie, pas une capture KiCad](apercu_empreinte.png)

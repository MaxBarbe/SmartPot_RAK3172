# Antenne KiCad : variante GEO010 calculée à 868 MHz

La variante actuellement retenue pour examen est **[IFA_GEO010_868_PROVISOIRE.kicad_mod](GEO010_868/SmartPot_GEO010_868.pretty/IFA_GEO010_868_PROVISOIRE.kicad_mod)**. [Guide d’import](GEO010_868/IMPORT_KICAD.md) · [Archive KiCad](../CST/ANTENNE_GEO010_REFERENCE/ANTENNE_GEO010_868_KICAD.zip).

**Calcul de travail : −40,26 dB à 868 MHz sur 30 240 cellules. Convergence spatiale non obtenue : les contrôles donnent −3,49 et −13,60 dB.** Ce n’est pas une garantie RF de l’antenne physique ou de la carte assemblée. Le fichier est provisoire ; l’import natif et le DRC KiCad restent à vérifier.

1 = RF ; 2 = GND, avec branche de court-circuit IFA intentionnelle. Le port CST n’est pas une piste à ajouter.

[Étude et projets CST GEO010](../CST/ANTENNE_GEO010_REFERENCE/README.md).

![Déplacement du creux vers 868 MHz, résultats non convergés](GEO010_868/S11_868_non_converge.png)

L’ancienne géométrie GEO012 reste disponible dans [SmartPot_Antenne.pretty](SmartPot_Antenne.pretty/IFA_868_CANDIDAT_NON_VALIDE.kicad_mod), avec son [ancien guide](IMPORT_KICAD.md). Son essai −26,65 dB était lui aussi non convergé.

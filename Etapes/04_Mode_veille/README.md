# 4. Mode veille

Réduire la consommation entre deux acquisitions.

## Fichiers

- [Deuxième sketch avec veille](../../Firmware/AS7341_TTN_Veille/AS7341_TTN_Veille.ino)
- [Cycle et procédure de vérification](../../Firmware/AS7341_TTN_Veille/README.md)
- [Comparaison des deux sketches](../../Firmware/README.md)

## État au 16 décembre 2026

Compilation réussie. Réveil par timer toutes les 60 s, mesure, veille interne du capteur et veille du RAK entre les événements. Téléversement, réception répétée et courant réel restent à vérifier. Cette veille est temporelle, sans protection basse du LIC.

[Retour aux cinq étapes](../README.md).

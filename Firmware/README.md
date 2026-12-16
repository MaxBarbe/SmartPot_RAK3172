# Firmware SmartPot

Deux sketches Arduino indépendants, pour RAK3172-E et AS7341. Ouvrir le fichier `.ino` dans son dossier du même nom.

| Sketch | Fonctionnement | Validation |
|---|---|---|
| [AS7341_TTN_Test](AS7341_TTN_Test/README.md) | Lecture et envoi toutes les 60 s, sans veille explicite | Mesures reçues dans TTN, Node-RED, InfluxDB et Grafana |
| [AS7341_TTN_Veille](AS7341_TTN_Veille/README.md) | Timer 60 s, veille du RAK et veille interne du capteur entre les acquisitions | Compilation réussie ; téléversement, répétition des envois et courant à vérifier |

Le format reste identique : FPort 2, deux octets poids fort puis faible, décodés en `lumiere_brute`. Le décodeur commun est [decoder_ttn.js](AS7341_TTN_Test/decoder_ttn.js). Les identifiants réseau déjà enregistrés dans le RAK sont réutilisés ; aucune clé n’est inscrite dans le code. La veille temporelle ne protège pas le supercondensateur contre une tension trop basse.

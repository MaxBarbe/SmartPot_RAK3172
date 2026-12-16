# AS7341 → TTN avec veille

Variante du [sketch simple](../AS7341_TTN_Test/README.md), avec le même câblage, les mêmes dépendances et le même format de données. Ouvrir `AS7341_TTN_Veille.ino` dans Arduino IDE.

## Veille ajoutée le 16 décembre 2026

Le terme « governor » est généralement employé sous Linux pour la gestion de fréquence du processeur. Ici, le RAK3172 utilise les API de basse consommation RUI3 et un timer, selon le [modèle événementiel recommandé par RAK](https://github.com/RAKWireless/RUI3-Best-Practice/blob/main/Tips-n-Tricks.md).

Le timer déclenche `mesurerEtEnvoyer()`. Le capteur est réveillé, lu, puis ses blocs internes sont désactivés ; son alimentation physique reste branchée. Le RAK demande ensuite l’envoi asynchrone, la pile LoRaWAN gère la radio et les fenêtres de réception de classe A. Le code utilisateur dort entre les événements. Aucun pilotage par VBAT_OK ni changement du PCB n’est effectué.

Après téléversement : vérifier plusieurs mesures espacées d’environ une minute dans TTN et le graphique, puis mesurer le courant entre les acquisitions. Le convertisseur USB/UART, les voyants et le régulateur du breakout peuvent consommer même lorsque le MCU et le capteur dorment. Aucun courant minimal ni gain d’autonomie n’est revendiqué sans mesure.

Compilation de cette version avec veille réussie sur RAK RUI STM32 4.3.0 : **169 576 octets de Flash (84 %)**, **34 712 octets de RAM (71 %)**. Cette version n’a pas encore été téléversée ni validée en veille sur le matériel.

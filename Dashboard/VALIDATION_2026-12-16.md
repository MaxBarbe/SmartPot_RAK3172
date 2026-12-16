# Validation du dashboard — 16 décembre 2026

## Montage et chaîne de données

AS7341 en I²C → RAK3172-E, sketch RUI3 → LoRaWAN EU868 → application TTN `pot-fleur` → MQTT TLS → Node-RED → InfluxDB → graphiques.

Le montage de test utilise un envoi toutes les 60 secondes sur FPort 2. Deux octets poids fort puis faible donnent le champ `lumiere_brute`. La valeur est le canal Clear brut, en comptes ; aucun étalonnage en lux n’a été réalisé.

## Résultats observés

| Vérification | Résultat |
|---|---|
| État du nœud MQTT | « Connecté » ; journal Node-RED confirmant MQTT TLS sur le port 8883 |
| Lecture directe d’InfluxDB | `161` à `2026-12-16T09:45:04.598Z`, soit 10:45:04 à Paris |
| Page du graphique Node-RED | Quatre mesures réelles affichées : 161, 153, 161, 161 ; dernière réception 10:48:04 |
| Requêtes des courbes Grafana | Sept valeurs réelles par courbe ; dernières valeurs au contrôle : lumière 68, RSSI −114 dBm, SNR −5,3 dB |
| Accès utilisateur à Grafana | Ouverture confirmée par l’utilisateur |

Un contrôle supplémentaire avant publication a retrouvé **17 valeurs par courbe**, avec lumière **151**, RSSI **−98 dBm** et SNR **6,8 dB** en dernière position.

Ces relevés correspondent à des instants successifs, d’où des dernières valeurs différentes. Aucun point artificiel n’a été ajouté. Le graphique Node-RED relit InfluxDB toutes les 15 secondes et présente les trois dernières heures. Grafana est configuré pour une actualisation de 30 secondes.

## Réseau et persistance

La connexion MQTT expirait le 15 décembre. Le 16 décembre, elle fonctionne après passage au partage de connexion et redémarrage de Docker. La cause exacte du blocage sur l’accès précédent n’est pas identifiée. L’historique est stocké dans un volume Docker ; l’affichage peut relire les données après réouverture.

## Limites et suite

Ces essais valident le transport et la visualisation des mesures sur le montage RAK3172-E. Ils ne constituent pas une validation RF de la carte V5, un étalonnage du capteur ou une mesure d’autonomie. La veille, la consommation et les corrections d’alimentation du LIC restent à traiter.

La clé TTN, les mots de passe et les fichiers d’exécution restent locaux et exclus de Git. Après clonage : exécuter `python3 start.py` depuis `Dashboard/`, puis configurer une clé TTN de lecture dans le serveur MQTT Node-RED.

# Dashboard SmartPot V5

Chaîne : TTN MQTT TLS → Node-RED 4.1.18 → InfluxDB 2.7 → Grafana 12.3.

[Présentation du projet](../README.md) · [Firmware et format des mesures](../Firmware/AS7341_TTN_Test/README.md)

## Organisation

| Fichier / dossier | Rôle |
|---|---|
| `start.py` | Initialise les fichiers locaux sans écraser un montage existant, puis démarre Docker Compose |
| `compose.yaml` | Décrit les trois services et leurs volumes persistants |
| `node-red/` | Flux de réception, validation et écriture des mesures |
| `grafana/dashboards/` | Définition des panneaux et courbes |
| `grafana/provisioning/` | Configuration automatique de la base et du dashboard |
| `.env.example` | Modèle de configuration sans secret |
| `.env`, `runtime/` | Fichiers locaux exclus de Git |

## Démarrer

Depuis ce dossier : `python3 start.py` (Docker Desktop doit fonctionner).
- Éditeur Node-RED : http://localhost:1880
- **Graphique Node-RED : http://localhost:1880/dashboard/lumiere**
- InfluxDB : http://localhost:8086
- Grafana : http://localhost:3000/d/smartpot-v5

Identifiant Grafana/InfluxDB : `maxime`. Mots de passe locaux dans `.env`, jamais à publier. Les ports sont accessibles uniquement depuis ce Mac. Données persistées dans des volumes Docker. `docker compose stop` arrête les services sans effacer l’historique.

## Brancher TTN

Node-RED → double-clic TTN → crayon du serveur → Security : utilisateur `pot-fleur@ttn`, mot de passe = clé API TTN autorisée à lire les messages de cette application. Serveur `eu1.cloud.thethings.network`, TLS vérifié, port 8883, topic `v3/pot-fleur@ttn/devices/pot-fleur/up`, sortie JSON. Cliquer Done puis Deploy. Aucun droit d’écriture/downlink nécessaire.

Sur le Mac utilisé pour le test, une clé TTN dédiée a été créée le 15/12/2026 avec le seul droit de lecture du trafic, puis enregistrée et chiffrée dans Node-RED. Aucun droit de modification ni de downlink accordé. Ne pas utiliser AppSKey/NwkSKey comme mot de passe MQTT. Aucune clé ne doit entrer dans Git. Les fichiers d’exécution et `.env` sont ignorés.

## Données

`uplink_message.decoded_payload.lumiere_brute`, entier 0…65535, port 2. Mesure Clear brute AS7341, pas des lux. Horodatage réel TTN conservé ; meilleur SNR parmi les passerelles, RSSI de cette même passerelle. Les messages invalides sont rejetés. Pas de génération de mesures de démonstration dans la base.

Flux et dashboard provisionnés automatiquement au premier démarrage. Les modifications réalisées dans Node-RED vivent dans `runtime/` ; exporter les changements utiles vers `node-red/flows.json` pour les versionner sans identifiants. Le mot de passe et le token InfluxDB ne se changent pas en modifiant seulement `.env` après initialisation.

Sources : [TTN Node-RED](https://www.thethingsindustries.com/docs/integrations/other-integrations/node-red/receive/), [InfluxDB Docker Compose](https://docs.influxdata.com/influxdb/v2/install/use-docker-compose/), [Grafana provisioning](https://grafana.com/docs/grafana/latest/administration/provisioning/).

## État vérifié le 16/12/2026

- MQTT TLS connecté à TTN sur le partage de connexion, après expiration sur le réseau précédent.
- Mesure réelle `lumiere_brute = 161` enregistrée dans InfluxDB à 10:45:04 (Paris).
- Graphique Node-RED affiché avec les mesures réelles et leur horodatage.
- Les requêtes des trois courbes Grafana (lumière, RSSI, SNR) retournent des mesures réelles.
- Clé de lecture TTN chiffrée dans Node-RED et exclue de Git ; aucun droit d’écriture/downlink accordé.

[Rapport de validation et limites](VALIDATION_2026-12-16.md). Si MQTT ne se connecte plus, vérifier Docker, l’état du réseau et l’accès à `eu1.cloud.thethings.network:8883`. Le partage de connexion a résolu le blocage observé ; la cause précise sur l’ancien réseau n’a pas été établie.

## Graphique dans Node-RED

FlowFuse Dashboard 1.40.1 affiche la dernière lumière reçue, son horodatage et les points des trois dernières heures. Le flux « SmartPot — Graphique lumière » relit InfluxDB toutes les 15 secondes. L’historique est conservé après réouverture ; aucune valeur artificielle ajoutée. Les dépendances npm sont verrouillées et installées par `start.py`.

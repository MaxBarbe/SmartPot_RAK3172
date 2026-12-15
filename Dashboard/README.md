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
- Node-RED : http://localhost:1880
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

## État vérifié le 15/12/2026

- Node-RED, InfluxDB et Grafana démarrés ; les trois services HTTP répondent 200.
- Dashboard provisionné ; connexion Grafana → InfluxDB vérifiée par le contrôle de santé.
- Clé MQTT en lecture seule enregistrée dans `runtime/node-red/flows_cred.json`, chiffrée par Node-RED et exclue de Git.
- Connexion TCP/TLS à `eu1.cloud.thethings.network:8883` en expiration de délai depuis le Mac et depuis Docker. La cause exacte (réseau, filtrage, routage ou serveur) n’est pas établie.
- Aucune réception MQTT ni écriture de mesure réelle dans cette installation encore validée. Pas de données artificielles ajoutées pour remplir les graphiques.

Essayer un autre accès Internet (partage de connexion), garder Docker démarré puis attendre un nouvel envoi. Le nœud MQTT doit passer à « Connecté » ; la courbe apparaît après réception. Ne pas modifier le port en 1883 non chiffré.

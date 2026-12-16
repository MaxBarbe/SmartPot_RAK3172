# Test AS7341 -> application TTN existante

Sketch de test pour **AS7341 uniquement**, RAK3172 / RAK3172-E et RUI3. AS7343 et les autres variantes AS734x ne sont pas declares compatibles avec ce pilote. Aucune modification du schema KiCad n'est effectuee.

## Ce que fait le sketch

- Reutilise les identifiants ABP deja presents en memoire du RAK : aucune cle n'est inscrite dans le code.
- Suppose que LoRaWAN, ABP, EU868 et les identifiants TTN sont deja configures, comme lors du test AT reussi. Le sketch simplifie ne les reconfigure pas et ne les controle pas.
- Lit un AS7341 a l'adresse I2C 0x39, gain 16x, ATIME=29 et ASTEP=599 (environ 50 ms d'integration par banque).
- Envoie **une mesure toutes les 60 secondes**, canal Clear brut, FPort 2, deux octets poids fort puis faible. Ce n'est pas une valeur en lux.
- Affiche les erreurs du capteur et n'envoie aucune fausse mesure si son initialisation ou sa lecture echoue.
- Une acceptation locale ne garantit pas la reception TTN : verifier Live data. Le callback de diagnostic TX a ete retire pour simplifier le code.

## Cablage

Pour un **module breakout explicitement compatible alimentation et logique 3.3 V** : SDA vers PA11 (pad 10 du module RAK), SCL vers PA12 (pad 9), masse commune, alimentation selon la fiche du breakout. La puce AS7341 nue ne doit pas etre assimilee a un breakout 3.3 V : verifier ses tensions et l'adaptation des niveaux avant branchement. Sur la SmartPot, J7 expose PWR/SDA/SCL/GND ; sur la carte d'evaluation suivre son propre brochage. L'antenne doit etre raccordee lors de l'emission.

## Dans Arduino IDE

1. Installer **Adafruit AS7341** et ses dependances proposees (notamment Adafruit BusIO) dans le gestionnaire de bibliotheques.
2. Ouvrir `AS7341_TTN_Test.ino`. Choisir le BSP **RAKwireless RUI STM32 Boards**, carte **WisDuo RAK3172 Evaluation Board** pour le RAK3172-E utilise, et le port serie de l'adaptateur.
3. Televerser le sketch selon le guide RAK. Le sketch n'ecrit pas de nouveaux identifiants ; verifier les parametres AT si l'outil de televersement a efface la configuration.
4. Ouvrir le moniteur serie a **115200 bauds**. Le sketch attend 3 secondes puis effectue une premiere mesure puis un envoi toutes les 60 secondes. Pas de while(!Serial) qui bloquerait sans moniteur.
5. Dans TTN, ouvrir **pot-fleur -> appareil -> Live data**, puis installer `decoder_ttn.js` dans **Payload formatters -> Uplink -> Custom JavaScript**. Le champ decode est `lumiere_brute`.

Exemple de codage : Clear=1234 -> `04 D2` en hexadecimal -> `lumiere_brute: 1234`. L'appareil doit garder le DevAddr et les deux cles de session de son enregistrement ABP. Ne pas desactiver les compteurs de trames TTN pour contourner un probleme de session.

## Verification realisee le 15 decembre 2026

Version simplifiee : une mesure et un envoi toutes les 60 secondes. Compilation avec **RAK RUI STM32 4.3.0**, cible `rak_rui:stm32:WisDuoRAK3172EvaluationBoard`, Adafruit AS7341 **1.4.1**, BusIO **1.17.4**.  Le RAK avait annonce RUI3 4.2.4 avant ce travail : la compilation realisee ici utilise le SDK 4.3.0, et non ce firmware ancien. Le sketch a ensuite été téléversé par l’utilisateur ; des messages reçus chaque minute et leur décodage `lumiere_brute` ont été observés dans TTN. L’utilisateur a confirmé une variation de la mesure lors du déplacement / changement d’éclairage du capteur. Ce test ne constitue pas un étalonnage en lux ni une validation RF de la V5.

Sources :
- [Guide RAK3172](https://docs.rakwireless.com/product-categories/wisduo/rak3172-module/quickstart/)
- [Interfaces RAK3172](https://docs.rakwireless.com/product-categories/wisduo/rak3172-module/interface-access/)
- [API et bonnes pratiques RUI3](https://github.com/RAKWireless/RUI3-Best-Practice/blob/main/Tips-n-Tricks.md)
- [Pilote officiel Adafruit AS7341](https://github.com/adafruit/Adafruit_AS7341)

## Intervalle de test

`INTERVALLE = 60000` fixe un essai d’envoi toutes les 60 secondes, avec première mesure immédiate après initialisation. Une erreur de lecture attend l'intervalle suivant et ne transmet pas de fausse mesure. L'acceptation radio et les restrictions de duty cycle peuvent empecher une emission ; une reception chaque minute n'est pas garantie. Intervalle destine a un essai court : pour un usage permanent sur TTN, ajuster la cadence au temps d'antenne et a la politique d'utilisation du reseau. Ce sketch simple n’active pas la veille. La variante avec veille est conservée séparément dans [AS7341_TTN_Veille](../AS7341_TTN_Veille/README.md).

## Suite : historique et visualisation

Voir le [dashboard Node-RED → InfluxDB → Grafana](../../Dashboard/README.md). La réception MQTT, le stockage et les graphiques ont été vérifiés le 16 décembre sur partage de connexion.


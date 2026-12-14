# HISTORIQUE - liaison PA7 retiree le 14 decembre 2026

# V5 : surveillance du stockage et veille logicielle

Mise à jour du 2 décembre 2026. La V5 reste provisoire : routage contrôlé, mais fonctionnement sur carte et firmware non validés.

## Connexion ajoutée

U3.13 (VBAT_OK) → VBAT_OK_RAW → R10 (120 kΩ) → BAT_OK_WAKE → U1.13 (PA7).
R11 (470 kΩ) relie BAT_OK_WAKE à GND. R10 et R11 sont en **0603, 1 %, au dos du PCB**, sous la zone du module. PA7 était inutilisée ; ses fonctions SPI1_MOSI et GPIO ne doivent pas être utilisées simultanément.

Le BQ25570 produit un signal haut voisin de VSTOR, qui peut dépasser l'alimentation du RAK. Le diviseur ramène ce signal à environ 3.198 V au maximum nominal du stockage. Courant du pont à ce point : 6.80 µA. Aucun pull interne sur PA7 ; garder le RAK alimenté par PWR. Cette entrée n'est pas une protection indépendante contre une alimentation absente ou une surtension extérieure.

## Valeurs et seuils

| Fonction | Résistances | Valeur nominale |
|---|---|---|
| Seuil bas | ROK1=4,12 MΩ, ROK2=7,87 MΩ | 3.521 V |
| Seuil haut | ROK3=1,02 MΩ ajouté au calcul | 3.821 V |
| Écart | ROK3/ROK1 × 1,21 V | 0.300 V |
| Limite de charge | ROV1=5,62 MΩ ; ROV2=6,81 MΩ | 4.014 V |
| Sortie buck | ROUT1=4,64 MΩ ; ROUT2=8,25 MΩ | 3.361 V |

Formules TI (§7.3.3–7.3.4, §7.3.6), avec VBIAS=1,21 V :
- Vbas = VBIAS × (1 + ROK2/ROK1).
- Vhaut = VBIAS × (1 + (ROK2+ROK3)/ROK1).
- VBAT_OV = 1,5 × VBIAS × (1 + ROV2/ROV1).
- VOUT = VBIAS × (1 + ROUT2/ROUT1).

ROK1+ROK2+ROK3 = 13,01 MΩ, proche des 13 MΩ recommandés environ par TI. Les anciennes ROV1=7,15 MΩ et ROV2=8,66 MΩ totalisaient 15,81 MΩ ; elles sont remplacées par une paire totalisant 12,43 MΩ. La limite reste proche de 4 V. Les anciennes références fournisseur LCSC de ROV1/ROV2 sont retirées : choisir les nouvelles résistances avec les valeurs et tolérances indiquées. Les composants parallèles B1 restent DNP.

Ces seuils surveillent VSTOR (qui suit VBAT quand le commutateur interne est fermé), pas directement PWR. Les valeurs sont calculées ; les tolérances du circuit et des résistances déplacent les commutations réelles. Le stockage doit accepter la limite de charge avec ses tolérances.

## Cycle attendu et programme à réaliser

1. Au démarrage, configurer PA7 en entrée sans pull et installer la source de réveil avant de dormir.
2. Si le signal est bas, ne pas lancer de mesure ni de transmission ; entrer dans un mode de veille conservant le réveil externe.
3. En charge, à environ 3,82 V, VBAT_OK passe haut : front montant sur PA7, reprise des tâches.
4. En décharge, à environ 3,52 V, VBAT_OK passe bas : arrêter proprement les tâches et la radio, puis dormir.
5. Entre les seuils, le BQ conserve son état ; les tâches ne doivent pas se relancer sur un simple temporisateur si le signal reste bas.

Le gestionnaire d'interruption signale l'événement ; la boucle principale effectue les opérations de veille. Vérifier de nouveau le niveau juste avant de dormir pour éviter de perdre un front montant. À la sortie de veille, vérifier le niveau avant toute émission. Tester le mode choisi avec la version RUI3/Arduino ou STM32 utilisée. Aucun firmware n'a été ajouté ni déclaré fonctionnel par cette modification matérielle.

VOUT_EN reste reliée à VSTOR : il s'agit d'une **veille logicielle**, pas d'une coupure matérielle du RAK. Si le stockage continue de se vider, le RAK peut finir par s'éteindre ; le redémarrage doit aussi respecter le niveau bas de VBAT_OK.

## Vérifications et limites

La vérification aux coins (résistances 1 %, enveloppe BQ ±2 %, sortie VBAT_OK chargée à moins de 10 µA, fuite GPIO TT ±150 nA) donne un niveau haut minimal de 2.529 V, supérieur au VIH conservateur de 2.431 V. Le haut maximal estimé est 3.326 V. Voir [calculs](Audit_hysteresis_V5.json). Ces calculs statiques ne remplacent pas un essai du démarrage, du réveil et de la chute de tension en émission.

La reprise locale de deux sorties du BQ et d'une liaison de masse libère les dégagements pour la nouvelle piste. Le cuivre de l'antenne et sa ligne RF restent inchangés. Le routage utilise des segments droits et des coudes à 45° ; les plans sont remplis avant DRC. Les contrôles portent sur les règles configurées, pas sur l'adaptation RF ou l'autonomie.

Sources : [TI BQ25570](https://www.ti.com/lit/ds/symlink/bq25570.pdf), [RAK3172](https://docs.rakwireless.com/product-categories/wisduo/rak3172-module/datasheet/), [STM32WLE5](https://www.st.com/resource/en/datasheet/stm32wle5cb.pdf).

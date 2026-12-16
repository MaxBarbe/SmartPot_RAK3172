#include <Wire.h>
#include <Adafruit_AS7341.h>

Adafruit_AS7341 capteur;
uint8_t message[2];
const uint32_t INTERVALLE = 60000; // Test : une mesure par minute
bool capteurPret = false;

// Le timer RUI3 reveille le RAK pour mesurer et envoyer.
void mesurerEtEnvoyer(void *) {
  if (!capteurPret) return;

  capteur.powerEnable(true);
  delay(3);
  bool lectureOK = capteur.readAllChannels();
  uint16_t valeur = capteur.getChannel(AS7341_CHANNEL_CLEAR);
  capteur.disableAll(); // Arrete les mesures et met le capteur en veille interne

  if (!lectureOK) {
    Serial.println("Erreur de lecture");
    return;
  }
  Serial.print("Lumiere brute : ");
  Serial.println(valeur);
  message[0] = valeur >> 8;
  message[1] = valeur & 255;
  bool accepte = api.lorawan.send(2, message, 2, false, 1);
  Serial.println(accepte ? "Envoi accepte : verifier TTN" : "Envoi refuse");
  // RUI3 gere l'emission et les fenetres RX de classe A.
}

void setup() {
  Serial.begin(115200);
  delay(3000);
  // Les identifiants ABP et la region deja configures sont conserves.
  if (!api.lorawan.deviceClass.set(RAK_LORA_CLASS_A) ||
      !api.system.lpm.set(1) || !api.system.lpmlvl.set(1)) {
    Serial.println("Erreur configuration classe A / basse consommation");
    return;
  }
  Wire.begin();
  capteurPret = capteur.begin();
  if (!capteurPret) {
    Serial.println("Capteur AS7341 non trouve");
    return;
  }
  capteur.setATIME(29);
  capteur.setASTEP(599);
  capteur.setGain(AS7341_GAIN_16X);
  capteur.enableLED(false);
  capteur.disableAll();

  if (!api.system.timer.create(RAK_TIMER_0, mesurerEtEnvoyer, RAK_TIMER_PERIODIC) ||
      !api.system.timer.start(RAK_TIMER_0, INTERVALLE, nullptr)) {
    Serial.println("Erreur timer : pas d'envoi periodique");
    return;
  }
  mesurerEtEnvoyer(nullptr); // Premiere mesure immediatement
}

void loop() {
  api.system.sleep.all(); // Pas de boucle d'attente active entre les mesures
}

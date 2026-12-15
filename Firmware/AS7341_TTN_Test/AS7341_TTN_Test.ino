#include <Wire.h>
#include <Adafruit_AS7341.h>

Adafruit_AS7341 capteur;
uint8_t message[2];
const unsigned long INTERVALLE = 60000; // 60 secondes
unsigned long dernierEnvoi;
bool capteurPret = false;

void setup() {
  Serial.begin(115200);
  delay(3000);
  Wire.begin();
  capteurPret = capteur.begin();
  if (!capteurPret) {
    Serial.println("Capteur AS7341 non trouve");
    return;
  }
  capteur.setATIME(29);
  capteur.setASTEP(599);
  capteur.setGain(AS7341_GAIN_16X);
  dernierEnvoi = millis() - INTERVALLE; // Premiere mesure tout de suite
}

void loop() {
  delay(20);
  if (!capteurPret || millis() - dernierEnvoi < INTERVALLE) return;
  dernierEnvoi = millis();

  if (!capteur.readAllChannels()) {
    Serial.println("Erreur de lecture");
    return;
  }
  uint16_t valeur = capteur.getChannel(AS7341_CHANNEL_CLEAR);
  Serial.print("Lumiere brute : ");
  Serial.println(valeur);

  message[0] = valeur >> 8;
  message[1] = valeur & 255;
  bool accepte = api.lorawan.send(2, message, 2, false, 1);
  Serial.println(accepte ? "Envoi accepte : verifier TTN" : "Envoi refuse");
}

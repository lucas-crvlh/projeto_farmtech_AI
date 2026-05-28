#include <DHT.h>

#define DHT_MODEL DHT22

#define LDR_PIN 4
#define DHT_PIN 42
#define BTN_N 12
#define BTN_P 13
#define BTN_K 14
#define RELAY_PIN 16

#define TOMATO_HUMIDITY_MIN 40.0
#define TOMATO_PH_MIN 5.8
#define TOMATO_PH_MAX 7.2
#define ADC_MAX 4095

DHT dht(DHT_PIN, DHT_MODEL);

bool tomato_npk_ok(bool n, bool p, bool k) {
  return (n && p && k);
}

float read_ph(int ldr_value) {
  return (ldr_value * 14.0) / ADC_MAX;
}

bool tomato_ph_ok(float ph) {
  return (ph >= TOMATO_PH_MIN && ph <= TOMATO_PH_MAX);
}

bool tomato_humidity_ok(float humidity) {
  return (humidity < TOMATO_HUMIDITY_MIN);
}

const char* decision_reason(bool dry_soil, bool ph_ok, bool npk_ok) {
  if (dry_soil && ph_ok && npk_ok) return "DRY_SOIL_PH_OK_NPK_OK";
  if (!dry_soil) return "HUMIDITY_SUFFICIENT";
  if (!ph_ok) return "PH_OUT_OF_RANGE";
  return "NPK_INADEQUATE";
}

void setup() {
  Serial.begin(115200);
  Serial.println("CSV,timestamp,humidity,temperature,ph,n,p,k,irrigation,reason");
  dht.begin();
  pinMode(BTN_N, INPUT_PULLUP);
  pinMode(BTN_P, INPUT_PULLUP);
  pinMode(BTN_K, INPUT_PULLUP);
  pinMode(RELAY_PIN, OUTPUT);
}

void loop() {
  float humidity = dht.readHumidity();
  float temperature = dht.readTemperature();
  bool n = (digitalRead(BTN_N) == HIGH);
  bool p = (digitalRead(BTN_P) == HIGH);
  bool k = (digitalRead(BTN_K) == HIGH);
  float ph = read_ph(analogRead(LDR_PIN));

  if (isnan(humidity) || isnan(temperature)) {
    Serial.println("Failed to read DHT sensor!");
    delay(2000);
    return;
  }

  bool dry_soil = tomato_humidity_ok(humidity);
  bool ph_ok = tomato_ph_ok(ph);
  bool npk_ok = tomato_npk_ok(n, p, k);
  bool irrigation_on = dry_soil && ph_ok && npk_ok;
  const char* reason = decision_reason(dry_soil, ph_ok, npk_ok);

  digitalWrite(RELAY_PIN, irrigation_on ? HIGH : LOW);

  Serial.print("CSV,");
  Serial.print(millis());
  Serial.print(",");
  Serial.print(humidity, 2);
  Serial.print(",");
  Serial.print(temperature, 2);
  Serial.print(",");
  Serial.print(ph, 2);
  Serial.print(",");
  Serial.print(n ? 1 : 0);
  Serial.print(",");
  Serial.print(p ? 1 : 0);
  Serial.print(",");
  Serial.print(k ? 1 : 0);
  Serial.print(",");
  Serial.print(irrigation_on ? "ON" : "OFF");
  Serial.print(",");
  Serial.println(reason);

  delay(2000);
}

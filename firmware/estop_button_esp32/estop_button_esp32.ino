// ============================================================================
// Robotic-Arm-Teleoperation-System — Physical 22mm NC E-STOP Button Firmware (v1.3.0)
// Wiring: 22mm Normally-Closed (NC) Mushroom E-STOP between GPIO4 and GND.
//   - Normal closed state: GPIO4 == LOW
//   - Button pressed (open circuit) or wire broken: GPIO4 == HIGH -> Immediate ESTOP:1 latch!
// ============================================================================

#include <Arduino.h>
#include <WiFi.h>
#include <WiFiUdp.h>

#define ESTOP_NC_PIN 4
#define LED_PIN      2

const char* WIFI_SSID = "YOUR_WIFI_SSID";
const char* WIFI_PASS = "YOUR_WIFI_PASSWORD";
const char* RELAY_IP  = "192.168.4.2";
const uint16_t RELAY_PORT = 40001;

WiFiUDP udp;
bool latchedEstop = false;
unsigned long lastBroadcastMs = 0;

static void broadcastPacket(const char* payload) {
  Serial.println(payload);
  if (WiFi.status() == WL_CONNECTED) {
    udp.beginPacket(RELAY_IP, RELAY_PORT);
    udp.print(payload);
    udp.endPacket();
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(ESTOP_NC_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  WiFi.mode(WIFI_STA);
  if (String(WIFI_SSID) != "YOUR_WIFI_SSID") {
    WiFi.begin(WIFI_SSID, WIFI_PASS);
  }
  Serial.println("READY:TELEOP_HW_ESTOP_V1.3");
}

void loop() {
  bool switchOpen = (digitalRead(ESTOP_NC_PIN) == HIGH);
  if (switchOpen && !latchedEstop) {
    delay(5); // 5ms contact debounce
    if (digitalRead(ESTOP_NC_PIN) == HIGH) {
      latchedEstop = true;
      digitalWrite(LED_PIN, HIGH);
      broadcastPacket("ESTOP:1");
    }
  }

  // Re-broadcast latched E-STOP every 100ms until explicit RESET on Serial after switch closed
  if (latchedEstop && (millis() - lastBroadcastMs >= 100)) {
    lastBroadcastMs = millis();
    broadcastPacket("ESTOP:1");
  }

  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();
    if (cmd == "RESET" && digitalRead(ESTOP_NC_PIN) == LOW) {
      latchedEstop = false;
      digitalWrite(LED_PIN, LOW);
      broadcastPacket("ESTOP:RESET");
    }
  }
}

#include "motion.h"
// Serial bench only. No motor pins configured. Send single bytes without newline.
Motion motion;
void setup() { Serial.begin(115200); }
void loop() {
  uint32_t now = millis();
  const bool clear = true; // simulated permissive input
  bool before = motion.locked;
  motion.tick(now, clear);
  if (Serial.available()) {
    switch (Serial.read()) {
      case 'A': motion.arm(clear); break;
      case 'F': motion.drive(30, 30, now, clear); break;
      case 'L': motion.drive(-25, 25, now, clear); break;
      case 'R': motion.drive(25, -25, now, clear); break;
      default: motion.stop();
    }
  } else if (before == motion.locked) return;
  Serial.print(motion.left);
  Serial.print(' ');
  Serial.print(motion.right);
  Serial.println(motion.locked ? " LOCKED" : " READY");
}

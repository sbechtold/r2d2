#include "controller/motion.h"
static Motion controller;
extern "C" {
void arm() { controller.arm(true); }
void halt() { controller.stop(); }
bool advance(uint32_t now, bool clear) {
  return controller.drive(30, 30, now, clear);
}
}

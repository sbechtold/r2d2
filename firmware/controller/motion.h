#pragma once
#include <stdint.h>

struct Motion {
  int left = 0, right = 0;
  bool locked = true;
  uint32_t last = 0;

  void stop() { left = right = 0; locked = true; }
  void arm(bool clear) {
    if (clear && locked) locked = false;
  }
  void tick(uint32_t now, bool clear) {
    if (!clear || ((left || right) && uint32_t(now - last) >= 250)) stop();
  }
  bool drive(int l, int r, uint32_t now, bool clear) {
    tick(now, clear);
    if (locked || l < -100 || l > 100 || r < -100 || r > 100) {
      stop();
      return false;
    }
    left = l;
    right = r;
    last = now;
    return true;
  }
};

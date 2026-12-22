#include "../firmware/controller/motion.h"
#include <cassert>
int main() {
  Motion m;
  assert(!m.drive(1, 1, 0, true));
  m.arm(true);
  assert(m.drive(10, -10, 10, true));
  m.tick(259, true);
  assert(!m.locked);
  m.tick(260, true);
  assert(m.locked && !m.left && !m.right);
  m.arm(true);
  assert(!m.drive(101, 0, 300, true));
  m.arm(true);
  assert(!m.drive(10, 10, 301, false));
  m.arm(true);
  assert(m.drive(10, 10, UINT32_MAX-100, true));
  assert(!m.drive(10, 10, 149, true));
}

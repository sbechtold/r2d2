import unittest
from robot import Robot, ROOMS, WORLD, route


class TestRobot(unittest.TestCase):
    def setUp(self):
        self.r = Robot()

    def trip(self, dest):
        self.assertTrue(self.r.command(dest))
        while self.r.path:
            self.r.step()
        self.assertEqual(self.r.pos, ROOMS[dest])

    def test_survey_and_all_pairs(self):
        self.assertEqual(tuple(self.r.state()["grid"]), WORLD)
        for a in ROOMS.values():
            for b in ROOMS.values():
                if a != b:
                    path = route(self.r.grid, a, b)
                    self.assertEqual(path[-1], b)
                    for (x,y), (i,j) in zip([a]+path, path):
                        self.assertEqual(abs(x-i)+abs(y-j), 1)
                        self.assertEqual(WORLD[j][i], ".")

    def test_unknown(self):
        self.assertIsNone(route([".?#."], (0,0), (3,0)))

    def test_delivery(self):
        self.r.command("cargo")
        self.r.command("Office")
        self.r.step()
        self.assertFalse(self.r.command("cargo"))
        self.r.command("obstacle")
        self.assertFalse(self.r.command("Kitchen"))
        self.r.command("obstacle")
        self.assertFalse(self.r.path)
        self.trip("Kitchen")
        self.assertTrue(self.r.loaded)
        self.r.command("cargo")
        self.assertFalse(self.r.loaded)
        self.assertFalse(self.r.history)

    def test_learning(self):
        self.r.command("learn")
        self.r.command("Office")
        self.r.command("stop")
        self.assertFalse(self.r.history)
        for _ in range(2):
            self.trip("Office")
            self.trip("Entry")
        self.assertEqual(self.r.state()["suggestion"], "Office")
        self.assertFalse(self.r.path)
        self.r.command("forget")
        self.assertFalse(self.r.history)

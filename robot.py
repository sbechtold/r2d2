"""Single-robot, discrete-cell delivery demo. No hardware access."""
import ctypes
import time
from collections import Counter, deque
from pathlib import Path

WORLD = (
    "###################",
    "#.....#.....#.....#",
    "#.....#.....#.....#",
    "#.................#",
    "#.....#.....#.....#",
    "###.#####.#####.###",
    "#.................#",
    "#.................#",
    "###.#####.#####.###",
    "#.....#.....#.....#",
    "#.................#",
    "#.....#.....#.....#",
    "#.....#.....#.....#",
    "###################",
)
ROOMS = dict(Kitchen=(3, 2), Office=(9, 2), Bedroom=(15, 2),
             Lounge=(3, 11), Entry=(9, 11), Dining=(15, 11))


def scan(grid, pose, world=WORLD):
    # Idealized ray endpoint for every cell in view, with known pose.
    x, y = pose
    for j, row in enumerate(world):
        for i in range(len(row)):
            steps = max(abs(i-x), abs(j-y), 1)
            for n in range(steps+1):
                a = round(x+(i-x)*n/steps)
                b = round(y+(j-y)*n/steps)
                grid[b][a] = world[b][a]
                if world[b][a] == "#":
                    break


def route(grid, start, goal):
    queue = deque([(start, [])])
    seen = {start}
    while queue:
        (x, y), path = queue.popleft()
        if (x, y) == goal:
            return path
        for a, b in ((x+1,y), (x-1,y), (x,y+1), (x,y-1)):
            if (0 <= b < len(grid) and 0 <= a < len(grid[b])
                    and grid[b][a] == "." and (a,b) not in seen):
                seen.add((a,b))
                queue.append(((a,b), path+[(a,b)]))
    return None


class Robot:
    def __init__(self):
        self.motor = ctypes.CDLL(str(Path(__file__).with_name("motion.so")))
        self.motor.advance.argtypes = [ctypes.c_uint32, ctypes.c_bool]
        self.motor.advance.restype = ctypes.c_bool
        self.motor.halt()
        self.pos = ROOMS["Entry"]
        self.grid = [list("?"*len(row)) for row in WORLD]
        self.path = []
        self.target = None
        self.loaded = False
        self.blocked = False
        self.history = Counter()
        self.learning = False
        self.status = "Ready"
        self.survey()

    def survey(self):
        # Replay a guided walk through the six named waypoints.
        for pose in [*ROOMS.values(), (9, 6), (9, 7)]:
            scan(self.grid, pose)

    def stop(self, reason):
        self.motor.halt()
        self.path = []
        self.target = None
        self.status = reason

    def command(self, action):
        if action == "stop":
            self.stop("Stopped")
        elif action == "obstacle":
            self.blocked = not self.blocked
            self.stop("Obstacle detected" if self.blocked else "Ready")
        elif action == "forget":
            self.learning = False
            self.history.clear()
        elif action == "learn":
            self.learning = True
        elif self.path or self.blocked:
            return False
        elif action == "cargo":
            self.loaded = not self.loaded
        elif action in ROOMS:
            path = route(self.grid, self.pos, ROOMS[action])
            if not path:
                self.status = "Already here" if path == [] else "No route"
                return False
            self.origin = self.pos
            self.path, self.target = path, action
            self.status = "Heading to " + action
            self.motor.arm()
        else:
            return False
        return True

    def step(self):
        if not self.path:
            return
        x, y = self.path[0]
        clear = not self.blocked and WORLD[y][x] == "."
        if not self.motor.advance(time.monotonic_ns()//1000000, clear):
            self.stop("Motion interlock")
            return
        self.pos = self.path.pop(0)
        scan(self.grid, self.pos)
        if not self.path:
            if self.learning:
                self.history[self.origin, self.target] += 1
            self.stop("Arrived at " + self.target)

    def state(self):
        choices = [(n, dest) for (origin, dest), n in self.history.items()
                   if self.pos == origin and n >= 2]
        return dict(grid=["".join(row) for row in self.grid], rooms=ROOMS,
                    pos=self.pos, path=self.path, status=self.status,
                    loaded=self.loaded, blocked=self.blocked, learning=self.learning,
                    suggestion=max(choices)[1] if choices else None)

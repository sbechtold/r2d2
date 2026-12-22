# R2-D2 | Indoor delivery robot

First milestone: try a room-to-room delivery from a phone and check the lower cargo bay fit. Everything runs on a computer. The robot has no live sensor or motor connection yet.

## Run a delivery

Use a Linux or macOS computer with Python 3.10+, Make and a C++17 compiler. Run from the repository root.

```sh
make test
make run
```

Open the printed link including the fragment. For a phone on the same trusted Wi-Fi, stop the server and run the following with the computer's actual LAN address.

```sh
HOST=192.168.1.42 make run
```

The simulator uses plain HTTP on port 8080. Anyone with the link on that network can share control until restart. Keep it off the internet. Closing the browser leaves simulated trips running.

1. Tap **Load item**, then **Kitchen**. The dot follows the planned path.
2. Tap **Add obstacle** mid-trip. Clear it and select a room again. Stop also cancels a trip.
3. At the destination tap **Unload item**. Loading and unloading are manual confirmations.
4. Enable **Learn trips**. Repeat Kitchen → Office → Kitchen twice. A frequent destination appears at Kitchen. Tap a room to confirm. **Forget trips** clears the in-memory counts for everyone.

The simulator reconstructs a synthetic grid using line-of-sight scans at known poses, then searches connected free cells. It treats the robot as a point and uses the C++ motion controller as a gate for each step. Turns, inertia, actual SLAM, battery drain and physical clearance are outside this model.

## Enclosure fit study

[OpenSCAD assembly](mechanical/body.scad) · [Bin](mechanical/stl/bin.stl) · [Sleeve](mechanical/stl/sleeve.stl) · [Dome](mechanical/stl/dome.stl)

All dimensions in mm. Run `make parts` with OpenSCAD installed to regenerate STL files in build/. The checked-in files use binary STL. The tentative body is 280 across and approximately 380 high before wheels, legs and lidar. The removable bin has 156 × 168 × 107 internal clearance, about 2.8 L before the finger hole. Print the bin first and test representative items. Review support under the wide sleeve opening and dome crown in the slicer. These are loose packaging models without retention, structural mounts, exterior detailing or a rated payload.

## Firmware bench

`make test` builds the shared C++ controller and host tests. For a separate serial trial open firmware/controller/controller.ino in Arduino IDE with an ESP32 development board selected. With the ESP32 Arduino core installed the equivalent example build is:

```sh
arduino-cli compile --fqbn esp32:esp32:esp32 firmware/controller
arduino-cli upload -p "$PORT" --fqbn esp32:esp32:esp32 firmware/controller
```

Set PORT to the board's serial port first. Use 115200 baud, no line ending. Send A to arm, then F, L or R to request a wheel pair. Any other byte stops. After 250 ms without a fresh motion command the controller locks and requires arming again. The sketch only prints requests. The permissive input is simulated. The board build and electrical behavior remain unverified.

See [hardware and navigation plan](docs/build.md) for the next milestones. Keep real floor plans, camera data and credentials out of this public repo.

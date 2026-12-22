# From simulation to an indoor courier

## Decisions before ordering parts

Measure the largest item and its mass, narrowest doorway, tightest turn, highest threshold and floor transitions. Choose a target runtime and either compact or full-size proportions. Start with one level and manual loading. The 280 mm body is a packaging trial. The overall footprint includes the outboard legs and feet.

## Proposed packaging and interfaces

| Assembly | First prototype | Decision or test |
| --- | --- | --- |
| Base | Two independently driven geared DC wheels with quadrature encoders in side feet, passive caster support | Test forward, reverse and in-place turns with ballast. Check stability with the bin out and loaded. |
| Power | Removable protected battery in a separate low base compartment below cargo, matched charger, protected motor branch and regulated compute supply | Choose voltage, driver and protection after measuring load, peak current, heat and stopping distance. Estimate usable Wh from measured average watts × target hours plus reserve. |
| Cargo | Front slide-out bin, rear stop, positive latch, closed sensor and removable liner | Interlock dispatch with latch state. Verify item access and no contact with wiring under braking. |
| Head | Fixed dome, front and rear cameras, elevated 360° lidar, cable path through crown | Check clear scan plane and camera view with mock-ups. Add low obstacle, bumper and downward edge sensing at base level. |
| Compute | Linux SBC above cargo, IMU near chassis center, separate ESP32 for wheels | Measure CPU, thermal and power margins with both cameras and mapping active before adding an ML accelerator. |

## Integration order

1. Build a rolling test platform before decorative panels. Keep drive power isolated during logic tests. Add an independent physical motor cutoff. With wheels lifted, verify encoder signs, limited wheel requests, stale commands, lost communications, low battery and fault latching. Require deliberate rearming. The serial sketch is a bench aid only.
2. Replace single-byte commands with sequenced, expiring wheel setpoints and telemetry for encoders, latch, battery and faults. Keep the phone at the destination-command level. Only the onboard controller may request wheel motion. Test stopping under load in a contained area away from stairs.
3. Record timestamped lidar, encoder and IMU data locally. Prototype ROS 2 with SLAM Toolbox and Nav2. Calibrate sensor transforms and odometry. Guide the robot through rooms, save a versioned occupancy map and label reachable handoff poses with approach headings. Verify relocalization after restart. Invalidate room poses when replacing a map.
4. Plan with the entire loaded footprint and measured stopping margin. Stop on lost localization, stale observations or edge detection. For a blocked route, ask the operator to clear the path or select another destination. Validate with stationary obstacles before supervised household trials.
5. Replace the demo server with paired, authenticated encrypted sessions and explicit control ownership. Add a guided mapping screen, an operator assistance request, live battery and latch state, and optional on-demand camera views. Keep video recording off by default.
6. Use the current opt-in origin-to-destination frequency baseline to evaluate a future local classifier with time of day and cargo state. Compare next-room accuracy against the baseline on later trips. Count rejected suggestions, allow deletion and require confirmation. Learned suggestions never arm motors or change motion limits.

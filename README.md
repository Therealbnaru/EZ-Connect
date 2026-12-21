![RoboCoach EZ Connect concept, one hub and four numbered receivers](kit.svg)

# EZ Connect

A wireless field control concept for VEX V5 practice and scrimmages. Four drivers pick up numbered receivers, plug them into their handheld controllers and check their stations on one hub. The operator selects autonomous or driver mode and starts a timed run. The long competition cables stay off the floor.

**Stage 01 · Bench investigation**  |  [Parts and costs](BOM.md)  |  [Test plan](BENCH.md)

![Proposed path from the hub through the receiver to the handheld and robot](link.svg)

## What changes on the field?

Each receiver would sit in the handheld’s center competition jack. The hub would send mode and enable state to the receivers. Each receiver would acknowledge fresh commands so the operator could see which stations responded. The handheld keeps its usual radio link to the robot. An acknowledgement alone cannot establish whether the robot stopped.

The first experiment uses one hub simulator and one receiver. A future retrofit could use a transmitter on an existing field controller. The original eight-piece idea uses four matched pairs. An integrated hub could reduce that to five devices and simplify setup. Neither design has passed a hardware test yet.

## Evidence so far

| Observation | What it tells us |
| --- | --- |
| A separate ESP32-S3 field board running 1.3.7 reported AUTO and DRIVER over Bluetooth | A practice timer can mirror that board’s state. Each recorded run lasted about 60 seconds. |
| The board’s buttons changed the mode and started runs | Monitoring worked. Wireless start and stop remain unverified. |
| A [community timer](https://github.com/Puzzlers100/TimingSwitch) connects to the competition port | Investigate its power path. Radio peak current, connector clearance and power-loss behavior are unknown. |

The reference board stays intact. Its firmware and design are outside this project. EZ Connect has no working wireless control firmware yet. Treat the drawings as industrial design studies. No event approval or safety certification is claimed.

## Keep the parts list current

Edit [parts.csv](parts.csv) whenever a part, price, quantity or purchasing decision changes. Run `python bom.py` or `py bom.py` and commit the updated report with the CSV. A GitHub Actions workflow also rebuilds the report after changes reach main and checks proposed edits on pull requests. It needs Actions enabled and permission to push to main. Price checks and inventory updates are manual. Git history records revisions.

[Official port photos](https://kb.vex.com/hc/en-us/articles/360036168431-Connecting-to-the-VEX-V5-Competition-Field) · [OpenFC wired reference](https://openfc.dev/) · [Earlier timer schematic](https://github.com/Puzzlers100/TimingSwitch/blob/master/Eagle%20Files/Schema.sch)

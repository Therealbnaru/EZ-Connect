# Bench notebook · 01

**Question** Can a compact receiver operate reliably without a battery?

### First session

- [ ] Photograph the handheld model and connector. Check the clearance around the center 8P8C jack. The two smaller Smart Ports use different connectors.
- [ ] With the breakout disconnected, map its terminal labels by continuity to the plug contacts and record the viewing orientation. Verify the reference ground independently. Stop if the reference is ambiguous.
- [ ] Keep the robot powered off and disconnected. Use a high-impedance DC voltmeter with leads in COM and V. Record unloaded readings against verified ground. Do not bridge contacts, use current mode across pins or inject voltage.
- [ ] Establish documented supply limits before considering load tests. A signal with a pull-up can show voltage yet provide little usable power. Leave the radio independently powered until the supply and isolation design are reviewed.

| Date | Controller revision | Adapter orientation | Contact and reference | State | DC volts | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Pending | | | | | | |

### Next experiments

1. Use two externally powered boards with LEDs only. Log sequence, mode, acknowledgements and elapsed time. Compare BLE and ESP-NOW on separate trials. Nordic BLE and ESP-NOW require different radio implementations.
2. Test cold boot, stale commands, two nearby hubs, dropped packets, brownouts, unplugging and reconnecting. Record worst observed delay. Any unintended enable or automatic resume blocks progression.
3. Verify actual disabled behavior with an isolated interface and motors disconnected. Removing power may release an electrical contact. A software timeout cannot handle an unpowered receiver. Stop if any fault allows enable.
4. Only after independent safety review, repeat with four receivers and measure skew, interference and power margin. Establish a separate physical stop path before motion tests.

### Decision log

| Decision | Current position | Evidence needed |
| --- | --- | --- |
| Power | Open | Supply rating and radio burst measurements |
| Link | Open | Loss, latency and recovery logs at field range |
| Mechanical | Center jack concept | Latch access, leverage and grip clearance |

# 08 — Roadmap (v2 Ideas)

Once **v1** (sealed 2-piece CNC water block + manual SMPS power) is fabricated, leak-tested, and benchmarked, the following upgrades are planned or open for community contributions.

| Priority | Upgrade | Description | Open Hardware Benefit |
| :---: | :--- | :--- | :--- |
| **1** | **v0 Build Complete — Add Sensor Logs** | **Done:** `v0` built, dry condensation test passed, bedside water loop powered. **Remaining:** record quantitative `°C` / `ΔT` sensor CSV logs & plot with `tools/plot_thermal_log.py` | Replaces `TBD` cells with measured cooling curves |
| **2** | **Finalize CAD Drawings & Quote** | Native Fusion archive (`cool4all.f3d`) and AP214 STEP files (`Waterblock_base.step`, `Waterblock_lid.step`) are **uploaded** with `G1/8"` BSP ports locked; remaining: verify `X` symmetry / `52 mm` clamp pitch & add 2D PDF drawings | Makes CNC manufacturing one-click reproducible |
| **3** | **Thermostatic Control (`W3230` / PID)** | Add an off-the-shelf `W3230` digital temperature controller or PID loop with waterproof `DS18B20`/NTC probes | Holds target water temp above dew point to cut condensation |
| **4** | **MOSFET PWM Fan & Peltier Regulation** | Replace always-on switching with low-side MOSFET PWM control for quieter night operation | Reduces fan noise and thermal cycling stress on `TEC1-12706` |
| **5** | **ESP32 / XIAO Smart Controller** | Add compact Wi-Fi microcontroller (`ESP32` or Seeed `XIAO`) for scheduling, sleep curves, and data logging | Automates CSV logging & remote setpoint tuning |
| **6** | **Custom 2-Layer Power/Controller PCB** | Consolidate SMPS terminals, `2 oz` copper high-current traces, MOSFET drivers, `5V` buck regulator, fan header, and probe jacks | Replaces loose screw-terminal wiring with one clean board |
| **7** | **Inline Flow Sensor & Dry-Run Cutoff** | Detect airlocks or stalled pumps and automatically shut off the Peltier if water stops circulating | Prevents icing/overheating during unattended overnight runs |
| **8** | **Continuous-Duty Brushless Pump Eval** | Benchmark quiet, long-life `5V`/`12V` brushless centrifugal pumps vs. brushed micro pumps (~500 h lifespan) | Improves overnight reliability while keeping heat dump low |
| **9** | **Bedside Enclosure** | Sheet-metal or 3D-printed housing with separated dry electronics bay, fan shrouds, quick-disconnect barbs, and drip tray | Moves project from bench prototype to safe bedside unit |

See [CONTRIBUTING.md](../CONTRIBUTING.md) if you want to tackle any item above!

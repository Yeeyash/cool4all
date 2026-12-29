# Cool4All Documentation Handbook

Welcome to the documentation index for the **Open-Source Thermoelectric Water-Cooled Mattress System (`Cool4All`)**. This handbook covers everything needed to understand the physics, source components, machine the custom 2-piece 6061-T6 aluminum water block, wire the 230V AC → 12V DC SMPS safely, assemble either the **v0 submerged-fin test rig** or **v1 CNC water block build**, and record real thermal benchmarks.

> **Start with safety:** Before plugging anything in, read [04 — Electrical Wiring & Safety](04-electrical-wiring-and-safety.md). This build uses 230V AC mains terminals alongside water and low-voltage DC pumps.

## Guide Index

| # | Guide | What It Covers |
| :---: | :--- | :--- |
| **01** | [Overview & Physics](01-overview-and-physics.md) | Why commercial bed chillers cost thousands, submerged fins vs. sealed blocks, pump heat-dump trap, and why 10 mm serpentine CNC channels work with ~1 W DC pumps |
| **02** | [BOM & Sourcing](02-bom-and-sourcing.md) | Full 17-item BOM synced from CSV, subsystem cost breakdown, status split, India/global equivalents, and CNC import landed-cost warning |
| **03** | [CAD & CNC Machining Guide](03-cad-and-cnc-guide.md) | Step-by-step Autodesk Fusion build for `WaterBlock_Base` & `WaterBlock_Lid`, caliper checklist, `G1/8"` vs `M8×1.25` thread selection, O-ring math, and STEP export |
| **04** | [Electrical Wiring & Safety](04-electrical-wiring-and-safety.md) | 230V AC mains rules on VMG Gold 12V 10A SMPS, 3-pin plug color-matching, 3-second Peltier polarity check, pump voltage danger warning, and 3 safe pump power options |
| **05** | [Assembly & Testing](05-assembly-and-testing.md) | Track A (`v0` submerged-fin rig) and Track B (`v1` CNC water block) step-by-step builds, leak test before power, tank height leveling, priming, and 3-stage test checklist |
| **06** | [Benchmarks & Test Logs](06-benchmarks-and-test-logs.md) | Expected theoretical design targets vs. measured data (`TBD`), results table, logging schema, and plotting instructions |
| **07** | [Troubleshooting & FAQ](07-troubleshooting-and-faq.md) | Quick fix-and-verify table for reversed Peltier polarity, airlocks, flow stalling, warm water, condensation, and SMPS checks |
| **08** | [Roadmap (v2 Ideas)](08-roadmap.md) | ESP32/XIAO control, W3230/PID thermostat, MOSFET PWM regulation, custom 2-layer PCB, flow sensor, and bedside enclosure |

## Quick Engineering Links

- **Master BOM CSV:** [hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv](../hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv)
- **Fusion Parameters CSV:** [hardware/cad/parameters.csv](../hardware/cad/parameters.csv)
- **CNC Manufacturing Spec:** [hardware/cad/README.md](../hardware/cad/README.md)
- **Hydronic & Stack Diagram:** [hardware/diagrams/hydronic-flow-and-stack.svg](../hardware/diagrams/hydronic-flow-and-stack.svg)
- **Electrical Wiring Diagram:** [hardware/diagrams/electrical-wiring-diagram.svg](../hardware/diagrams/electrical-wiring-diagram.svg)
- **CSV Log Template:** [data/test_log_template.csv](../data/test_log_template.csv)
- **Thermal Plotting Script:** [tools/plot_thermal_log.py](../tools/plot_thermal_log.py)
- **Photo/Render Checklist:** [images/README.md](../images/README.md)

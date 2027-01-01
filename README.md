# Cool4All — Open-Source Thermoelectric Water-Cooled Mattress System

![Status: v0 Built & Tested](https://img.shields.io/badge/v0%20prototype-built%20%26%20tested-brightgreen)
![Status: v1 CNC CAD Complete](https://img.shields.io/badge/v1%20CNC%20block-CAD%20complete%20%2F%20pre--fab-blue)
![Power: 12V 10A SMPS](https://img.shields.io/badge/power-12V%2010A%20(120W)%20SMPS-blue)
![Cold Block: 6061-T6 CNC](https://img.shields.io/badge/cold%20block-6061--T6%202--piece%20CNC-lightgrey)
![Hardware License: CC BY-SA 4.0](https://img.shields.io/badge/hardware-CC%20BY--SA%204.0-green)
![Software License: MIT](https://img.shields.io/badge/software-MIT-yellow)

A reproducible, open-source closed-loop **Peltier water-cooled mattress chiller** powered by a `12V 10A` SMPS, circulating chilled water through silicone tubing using a **`~1 W` `3V–6V DC` micro pump** and a custom **2-piece 6061-T6 CNC aluminum water block** with wide `10 mm` serpentine channels.

![Exploded CAD render of the Cool4All 2-piece CNC aluminum water block](images/cool4all_exploded.png)

> **Safety First:** This build uses **230V AC mains wiring** on screw terminals alongside a water loop. Always read [docs/04-electrical-wiring-and-safety.md](docs/04-electrical-wiring-and-safety.md) before wiring anything. **Never** connect the unlabelled `3V–6V DC` mini submersible pump directly to `230V AC` or straight to the `12V` SMPS rail.

---

## Why This Project Exists

Commercial active water-cooled beds routinely cost hundreds to thousands of dollars. On a warm mattress, trapped body heat pushes skin-pocket temperatures to **`33 °C–36 °C`**. Because water transfers heat roughly **25× faster than air**, holding circulated water just **`2 °C–4 °C` below room temperature** feels dramatically cooler against your back—without needing ice or complex compressor plumbing.

Most DIY Peltier builds stall on two hidden traps:
1. **Bare submerged fins** (`v0`) put live electronics and foam seams directly above water.
2. **Narrow generic water blocks** choke low-head hobby pumps, forcing builders into **`15 W–18 W` AC pumps** whose submerged motor heat cancels out most of a single `TEC1-12706`'s cooling capacity.

**Cool4All v1** solves both by pairing a **`~1 W` low-head DC pump** with a sealed **2-piece CNC aluminum block** featuring **three `10 mm`-wide serpentine channels** for low flow resistance and clean thermal isolation.

---

## Real Hardware & CAD Views

### Build Progress & Proof-of-Concept (`v0` Completed)
| Completed `v0` Bedside Test Rig | Dry Power-On Condensation Close-Up |
| :---: | :---: |
| ![Completed v0 submerged-fin prototype running beside mattress with clear cooling coil, reservoir container, and powered VMG Gold 12V 10A SMPS](images/v0-bedside-test-setup.jpg) | ![Macro close-up of cold-side aluminum heatsink fins showing condensation during the 2-minute dry power-on test](images/v0-condensation-closeup.jpg) |

> **v0 test status:** Track A (`v0` submerged-fin rig) is **built and power-on tested** — the 2-minute dry test confirmed immediate fan spin, warm hot-side fins, and visible condensation on the cold side; the bedside water loop was assembled and powered with pumps running. *(Floor photo shows the initial test layout; for regular use, elevate the SMPS on a dry surface away from water and raise the reservoir to mattress height for better pump head. Quantitative `°C` / `ΔT` sensor logs remain **`TBD`** in [docs/06](docs/06-benchmarks-and-test-logs.md).)*

### Heatsink Sandwich & In-Hand Hardware Kit
| Heatsink–Peltier–Heatsink Sandwich | Bench Hardware Flatlay |
| :---: | :---: |
| ![Close-up side profile aligning the large heatsink, TEC1-12706 Peltier, and small cold-side heatsink](images/v0-heatsink-sandwich.jpg) | ![Actual hardware components: VMG Gold 12V 10A SMPS, TEC1-12706 Peltier, aluminum heatsink, axial fan and chrome guard, 2x 3V-6V DC mini submersible pumps, silicone tubing, fastener bag, and 3-core AC mains cable](images/IMG_80602.jpg) |

### Autodesk Fusion Views (Water Block Assembly & Base)
| Assembly X-Ray (Modeled Threads) | Base Plate (Channels & O-Ring Groove) |
| :---: | :---: |
| ![Translucent Fusion assembly view showing Waterblock_lid over Waterblock_base with modeled G1/8 inch threads](images/Screenshot%202026-12-30%20015823.png) | ![Isometric Fusion view of Waterblock_base showing 3-pass serpentine channels, O-ring groove, and tapped holes](images/Screenshot%202026-12-30%20020344.png) |

| Base Plate (Top-Down Orthographic) | Top Lid (Barb Ports & Counterbores) |
| :---: | :---: |
| ![Top-down orthographic view of Waterblock_base](images/Screenshot%202026-12-30%20021005.png) | ![Top-down view of Waterblock_lid showing M3 counterbores, clamping holes, and diagonal G1/8 inch ports](images/Screenshot%202026-12-30%20020410.png) |

---

## System Diagrams (Illustrations)

### Hydronic Loop & Cooling Stack Cross-Section
![Closed-loop hydronic flow and cooling stack cross-section](hardware/diagrams/hydronic-flow-and-stack.svg)

### AC-to-DC Electrical Wiring Diagram
![Complete AC-to-DC electrical wiring diagram](hardware/diagrams/electrical-wiring-diagram.svg)

---

## At-a-Glance Specifications

| Parameter | Specification | Notes |
| :--- | :--- | :--- |
| **Thermoelectric Module** | `1× TEC1-12706` (`40 × 40 × 3.8 mm`) | `12V DC`, `~6A` max (`~60W`), `~25–35W` est. net cooling (sealed block) |
| **Power Supply** | VMG Gold `12V 10A` (`120W`) slim metal SMPS | `180–265V AC 50/60 Hz` label, BIS marked; `~6.3A` load (`~63%` utilization) |
| **Hot-Side Rejection** | Extruded aluminum heatsink (`~100×98×24 mm` ref.) + `CJY` `12V` fan | `~90×90×25 mm` BOM ref. + wire guard (`TODO`: verify exact size w/ calipers) |
| **Custom CNC Water Block** | `64 × 56 mm` 2-piece **Aluminum 6061-T6** (`As-Machined`) | `12 mm` base (`3 mm` floor) / `8 mm` lid; `3×` channels (`10 / 9 / 10 mm`, `9 mm` deep) |
| **Sealing & Fasteners** | `48 mm ID × 2.0 mm CS` NBR/silicone O-ring + `4× M3×12` SS | `25.0%` compression (`77.6%` fill); `2× G1/8"` BSP brass barbs to `6 mm` tubing |
| **Circulation Pump** | `3V–6V DC` micro submersible (`130–220 mA`, `~1 W`) | `80–120 L/h`, `~7.5 mm` OD side outlet, `40–110 cm` max lift |
| **Pump Power** | `LM2596` buck at `5.0V` *(rec.)* or spare `5V` USB | Temporary alt: `2×` identical pumps in series (stall/imbalance caveat) |
| **Reservoir & Tubing** | `1.0L–1.5L` insulated PP tank + `~8–10 m` silicone coil | `6 mm` ID kink-resistant clear tubing; keep tank at mattress height |
| **Target ΔT *(Theoretical)*** | `~2–4 °C` loaded / `~4–7 °C` idle tank / `~10–18 °C` dry | Measured test data: **`TBD`** ([docs/06](docs/06-benchmarks-and-test-logs.md)) |

---

## Estimated Cost Summary *(From BOM CSV)*

Computed directly from [hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv](hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv) (17 items; avg `~₹93.60 / USD`):

| Subsystem | Items | Est. USD | Est. INR | Share | Status Summary |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Custom Mechanical (CNC) | 2 | `$38.00` | `₹3,557` | `55.8%` | Pending fab *(quote est., excl. freight/duty)* |
| Thermal & Cooling | 5 | `$9.15` | `₹857` | `13.4%` | Ordered / In hand |
| Power & Control | 3 | `$7.95` | `₹744` | `11.7%` | 2 in hand, 1 local (`LM2596`) |
| Hydronic Loop | 3 | `$7.55` | `₹707` | `11.1%` | Ordered / In hand |
| Sealing & Fasteners | 4 | `$5.50` | `₹514` | `8.1%` | 1 in hand, 3 local (barbs, O-ring, M3) |
| **Total (`v1` CNC Build)** | **17** | **`$68.15`** | **`₹6,379`** | **`100.0%`** | **11 in hand (`$24.80`) · 4 local (`$5.35`) · 2 CNC (`$38.00`)** |

*Note: Off-the-shelf subtotal (excluding custom CNC block) is **`$30.15 USD / ₹2,822 INR`**. CNC estimates exclude international shipping, customs duties/IGST, and courier clearance fees—see [docs/02-bom-and-sourcing.md](docs/02-bom-and-sourcing.md).*

---

## `v0` Submerged-Fin Test Rig vs. `v1` CNC Cold Block

| Feature | Track A: `v0` Submerged-Fin Rig | Track B: `v1` Custom CNC Water Block |
| :--- | :--- | :--- |
| **Machining Required** | None (kit small heatsink dipped in tank) | 2-piece `6061-T6` 3-axis CNC (`Base` + `Lid`) |
| **Water / Electronics Separation** | Electronics sit above slotted container lid | Fully sealed internal loop separated from Peltier |
| **Splash / Condensation Risk** | Higher (open lid seam over fins) | Lower (O-ring + PTFE-sealed brass barbs) |
| **Flow Path Across Cold Side** | Return tube aimed at bare fins | Forced flow across `3× 10 mm` serpentine channels |
| **Pump Compatibility** | Works with `~1 W` `3V–6V DC` pump | Specifically tuned for `~1 W` `3V–6V DC` pump |
| **Est. Net Cooling *(Theoretical)*** | `~20–30 W` (`~2–4 °C` bed drop target) | `~25–35 W` (stronger thermal contact) |
| **Off-the-Shelf Cost Est.** | `~$30.15` (`~₹2,822`) | `~$68.15` (`~₹6,379`, incl. preliminary CNC est.) |

---

## Quick Navigation

| Section | Link | Description |
| :--- | :--- | :--- |
| **Docs Handbook** | [docs/README.md](docs/README.md) | Complete index for all guides |
| **01 — Physics** | [docs/01-overview-and-physics.md](docs/01-overview-and-physics.md) | Thermal tradeoffs, pump heat-dump trap & channel sizing |
| **02 — BOM & Sourcing** | [docs/02-bom-and-sourcing.md](docs/02-bom-and-sourcing.md) | Full 17-item BOM, status split, global equivalents & duty notes |
| **03 — CAD & CNC Guide** | [docs/03-cad-and-cnc-guide.md](docs/03-cad-and-cnc-guide.md) | Autodesk Fusion walkthrough, caliper checklist & STEP export |
| **04 — Wiring & Safety** | [docs/04-electrical-wiring-and-safety.md](docs/04-electrical-wiring-and-safety.md) | 230V AC mains, 3-sec polarity check & pump voltage safety |
| **05 — Assembly & Testing** | [docs/05-assembly-and-testing.md](docs/05-assembly-and-testing.md) | Track A (`v0`) + Track B (`v1`), leak test & 3-stage test |
| **06 — Benchmarks & Logs** | [docs/06-benchmarks-and-test-logs.md](docs/06-benchmarks-and-test-logs.md) | Theoretical targets vs. `TBD` measured results & CSV schema |
| **07 — Troubleshooting** | [docs/07-troubleshooting-and-faq.md](docs/07-troubleshooting-and-faq.md) | Fix-and-verify table & common maker FAQs |
| **08 — Roadmap** | [docs/08-roadmap.md](docs/08-roadmap.md) | `v2` PID, ESP32/XIAO, MOSFET PWM, custom PCB & enclosure |
| **CAD Files & Specs** | [hardware/cad/README.md](hardware/cad/README.md) · [cool4all.f3d](hardware/cad/cool4all.f3d) | Native Fusion archive, AP214 `.step` exports & `parameters.csv` |
| **Log Template & Plotter** | [data/test_log_template.csv](data/test_log_template.csv) · [tools/plot_thermal_log.py](tools/plot_thermal_log.py) | Ready-to-log CSV schema & ΔT plotting script |
| **Images & Renders** | [images/README.md](images/README.md) | Real hardware photo, Fusion screenshots & remaining photo checklist |

---

## Repository Structure

```text
cool4all/
├── README.md
├── LICENSE                 # MIT License (scripts under tools/)
├── LICENSE-HARDWARE        # CC BY-SA 4.0 (CAD, diagrams & docs)
├── CONTRIBUTING.md
├── .gitignore
├── hardware/
│   ├── bom/                # DIY_Peltier_Water_Cooled_Bed_BOM.csv
│   ├── cad/                # cool4all.f3d, Waterblock_base.step, Waterblock_lid.step, parameters.csv, README.md
│   └── diagrams/           # Self-contained SVG schematics
├── docs/                   # 01–08 build, physics, safety & troubleshooting guides
├── data/                   # test_log_template.csv
├── tools/                  # plot_thermal_log.py & requirements.txt
└── images/                 # Real hardware photo, Fusion screenshots, exploded render & README.md
```

## Open-Source Fabrication Note

The 2-piece CNC water block ([Waterblock_base.step](hardware/cad/Waterblock_base.step) and [Waterblock_lid.step](hardware/cad/Waterblock_lid.step)) is modeled with **`G1/8"` BSP** barb ports and designed for standard single-sided 3-axis CNC milling with **no tight-tolerance upcharges** and no anodizing—making it compatible with any local machine shop or online CNC service such as PCBWay. Double-check the `X`-axis symmetry (`+4 mm` margin on `+X`) and `52 mm` heatsink clamping hole pitch against your physical heatsink before submitting; PCBWay Quote IDs remain marked `TODO`.

## License & Contributing

- **Software & scripts (`tools/`):** [MIT License](LICENSE)
- **Hardware, CAD, diagrams & docs (`hardware/`, `docs/`, `data/`, `images/`):** [CC BY-SA 4.0](LICENSE-HARDWARE)
- **Contributions:** Bug fixes, real thermal benchmark CSVs, CAD tweaks, pump tests, and regional wiring guides are welcome—see [CONTRIBUTING.md](CONTRIBUTING.md).
- **Repository:** <https://github.com/Yeeyash/cool4all.git>

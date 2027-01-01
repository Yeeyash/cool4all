# 02 — Bill of Materials & Sourcing

All figures below are synced directly from [hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv](../hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv) (17 line items; implied average conversion rate **~₹93.60 / USD**).

> **Honest pricing note:** CNC water block costs (`$38.00` / `₹3,557`) are **preliminary quote estimates** and **exclude** international shipping, customs duties/IGST, and courier clearance fees. Replace them once actual PCBWay Quote IDs are locked.

![In-hand hardware components flatlay: VMG Gold 12V 10A SMPS, TEC1-12706, heatsink, fan + grill, fasteners/paste bag, 2x white DC micro pumps, clear tubing, and 3-core AC cord](../images/IMG_80602.jpg)

## Cost Summary

### By Subsystem

| Subsystem | Items | Est. Cost (USD) | Est. Cost (INR) | Share of Total |
| :--- | :---: | :---: | :---: | :---: |
| Custom Mechanical (CNC) | 2 | `$38.00` | `₹3,557` | `55.8%` |
| Thermal & Cooling | 5 | `$9.15` | `₹857` | `13.4%` |
| Power & Control | 3 | `$7.95` | `₹744` | `11.7%` |
| Hydronic Loop | 3 | `$7.55` | `₹707` | `11.1%` |
| Sealing & Fasteners | 4 | `$5.50` | `₹514` | `8.1%` |
| **Total (v1 CNC Build)** | **17** | **`$68.15`** | **`₹6,379`** | **`100.0%`** *(rounded)* |

*(Excluding the 2 custom CNC items, the off-the-shelf subtotal is **$30.15 USD / ₹2,822 INR**.)*

### By Sourcing Status

| Status | Items | Est. Cost (USD) | Est. Cost (INR) | Share of Total |
| :--- | :---: | :---: | :---: | :---: |
| Ordered / In Hand | 11 | `$24.80` | `₹2,322` | `36.4%` |
| To Source Locally | 4 | `$5.35` | `₹500` | `7.9%` |
| Pending Fab (Quote Est.) | 2 | `$38.00` | `₹3,557` | `55.8%` |
| **Total** | **17** | **`$68.15`** | **`₹6,379`** | **`100.0%`** |

---

## Full BOM — Grouped by Subsystem

### 1. Pending CNC Fabrication (`Pending Fab — Quote Est.`)

| # | Part Name | Specification | Supplier / Fab | Ref | Qty | Unit (USD) | Total (USD) | Total (INR) | Notes / TODO |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | CNC Water Block — Base Plate | Aluminum 6061-T6, As-Machined; `64×56×12 mm` body, 3-pass channels (`10/9/10 mm`, `9 mm` D), O-ring groove (`2.7×1.5 mm`), `4× M3×0.5`, `2× M4×0.7` | PCBWay (CNC) | `Waterblock_base.step` | 1 | `$22.00` | `$22.00` | `₹2,059` | CAD ready; `TODO`: verify pitch/symmetry & add Quote ID |
| 2 | CNC Water Block — Top Lid | Aluminum 6061-T6, As-Machined; `64×56×8 mm`, `4× M3` counterbores, `2× Ø4.5` clamp holes, `2× G1/8"` BSP tapped ports | PCBWay (CNC) | `Waterblock_lid.step` | 1 | `$16.00` | `$16.00` | `₹1,498` | CAD ready (`G1/8"` locked); `TODO`: add Quote ID |

### 2. Thermal & Cooling (`Ordered / In Hand`)

| # | Part Name | Specification | Supplier | Ref | Qty | Unit (USD) | Total (USD) | Total (INR) | Notes |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 3 | Thermoelectric Peltier Module | `TEC1-12706`; `40×40×3.8 mm`, `12V DC`, `6A` max (`~60W`, `Qmax ~50–60W`) | Robocraze (Kit) | `TEC1-12706` | 1 | `$2.15` | `$2.15` | `₹201` | Run 3-sec polarity check before paste |
| 4 | Large Aluminum Finned Heatsink | Extruded aluminum (`~100×98×24 mm` BOM ref.), 2× center clamping holes, 4× fan holes | Robocraze (Kit) | `HS-100x98-ALU` | 1 | `$3.20` | `$3.20` | `₹300` | `TODO`: Measure exact hole pitch w/ calipers |
| 5 | 12V DC Axial Fan + Wire Grill | `90×90×25 mm` BOM ref., `12V DC` (`~0.25–0.30A`), chrome guard + 4× screws | Robocraze (Kit) | `FAN-9025-12V` | 1 set | `$2.40` | `$2.40` | `₹225` | `TODO`: Verify exact frame size w/ calipers |
| 6 | Thermal Insulation Foam Gasket | Closed-cell white foam sheet with `40×40 mm` central cutout | Robocraze (Kit) | `FOAM-4040-INS` | 1 | `$0.55` | `$0.55` | `₹51` | Blocks hot-to-cold thermal bridging |
| 7 | Thermal Paste & Clamping Kit | `GD66` silicone paste + `2×` long clamping screws + `2×` black plastic insulating washers | Robocraze (Kit) | `GD66-CLAMP-KIT` | 1 set | `$0.85` | `$0.85` | `₹80` | Washers isolate screws thermally |

*(Note for Track A `v0` builders: the Robocraze kit also includes a small cold-side finned heatsink used only in the no-water-block submerged test rig; it is omitted from the `v1` CNC BOM because the custom block replaces it.)*

### 3. Hydronic Loop (`Ordered / In Hand`)

| # | Part Name | Specification | Supplier | Ref | Qty | Unit (USD) | Total (USD) | Total (INR) | Notes |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 8 | Mini Submersible DC Water Pump | `3V–6V DC` micro centrifugal, `130–220 mA` (`~1W`), `80–120 L/h`, `~7.5 mm` OD side outlet | Local Electronics Store | `PUMP-DC-3V6V` | 2 | `$1.10` | `$2.20` | `₹206` | `1×` active (`~1W` heat dump), `1×` spare |
| 9 | Flexible Silicone Water Tubing | Clear flexible tubing (`6 mm` ID, kink-resistant, `~8–10 m` coil) | Local Hardware / RO | `TUBE-SIL-6MM` | 1 roll | `$3.75` | `$3.75` | `₹351` | Mattress coil + reservoir loop |
| 10 | Insulated Water Reservoir Tank | `1.0L–1.5L` sealed PP container + external foam/cloth thermal wrap | Local Hardware | `TANK-1.5L-PP` | 1 | `$1.60` | `$1.60` | `₹150` | Houses pump & buffers thermal swings |

### 4. Sealing & Fasteners (`To Source Locally` + `Ordered / In Hand`)

| # | Part Name | Specification | Status | Ref | Qty | Unit (USD) | Total (USD) | Total (INR) | Notes |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 11 | Brass Hose Barb Fittings | `G1/8"` BSP Male to `6 mm` barbed tail, solid brass | **To Source Locally** | `BARB-G18-6MM` | 2 | `$1.85` | `$3.70` | `₹346` | Matches `G1/8"` ports in `Waterblock_lid.step` |
| 12 | Perimeter O-Ring | `48 mm ID × 2.0 mm CS`, 70A NBR or silicone | **To Source Locally** | `OR-48x2-NBR70` | 1 | `$0.40` | `$0.40` | `₹37` | `~25%` compression in `2.6×1.5 mm` groove |
| 13 | M3 × 12 mm SHCS Bolts | ISO 4762 `M3×0.5`, `12 mm` length, SS 304 Allen | **To Source Locally** | `SHCS-M3x12-SS` | 4 | `$0.10` | `$0.40` | `₹37` | Clamps lid onto base over O-ring |
| 17 | Assembly Consumables | PTFE thread seal tape, PVC electrical tape, nylon cable ties | Ordered / In Hand | `CONS-MISC-01` | 1 lot | `$1.00` | `$1.00` | `₹94` | Barb threads, dry splices, routing |

### 5. Power & Control (`Ordered / In Hand` + `To Source Locally`)

| # | Part Name | Specification | Status | Ref | Qty | Unit (USD) | Total (USD) | Total (INR) | Notes |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 14 | 12V 10A (120W) Slim Metal SMPS | VMG Gold `12V DC 10A`, `180–264V AC 50/60Hz`, BIS certified | Ordered / In Hand | `VMG-12V10A-120W` | 1 | `$5.90` | `$5.90` | `₹552` | Runs Peltier (`~6A`) + fan (`~0.3A`) |
| 15 | 3-Core AC Mains Cord + 6A Plug | Indian 3-pin `6A` plug top, `2 m × 0.75 sq mm` 3-core copper | Ordered / In Hand | `CORD-3PIN-6A` | 1 | `$1.20` | `$1.20` | `₹112` | Wire colors vary (see [04-wiring](04-electrical-wiring-and-safety.md)) |
| 16 | DC-DC Step-Down Buck Module | `LM2596` adjustable buck (`12V → 5V`, `3A` max) | **To Source Locally** | `LM2596-BUCK` | 1 | `$0.85` | `$0.85` | `₹80` | Powers pump safely at `5V` (alt: 5V USB) |

---

## Global Equivalents (Outside India)

| India Sourcing Ref | Generic International Equivalent |
| :--- | :--- |
| Robocraze Peltier kit (`TEC1-12706`) | Any `TEC1-12706` kit with `~100×98 mm` heatsink, `90 mm` fan, foam gasket, and `GD66`/generic paste |
| VMG Gold `12V 10A` BIS SMPS | UL/CE-listed `12V 10A` (`120W`) enclosed switching PSU (e.g., Mean Well `LRS-150-12` or `LRS-200-12`) |
| Indian 3-pin `6A` cord | Regional earthed 3-core mains cord (`L/N/PE`) matching local voltage & plug standard |
| Local `3V–6V DC` micro submersible pump | Generic `3V–6V DC` white cylindrical micro submersible pump (`80–120 L/h`, `~7.5 mm` OD outlet) |
| Pneumatic/RO `G1/8"` or `M8×1.25` barbs | Matching `1/8" BSP` (`G1/8"`) or `M8×1.25` male-to-`6 mm` brass hose barbs |
| Bearing shop `48×2` NBR 70A O-ring | Metric `48 mm ID × 2.0 mm CS` Buna-N (NBR) 70A or VMQ silicone O-ring |
| Budget alternative to custom CNC | Off-the-shelf `40×40 mm` aluminum water block (higher flow restriction; test carefully with ~1W pump) |

## Importing CNC Parts to India — Landed Cost Heads-Up

Even with a student/creator discount from an overseas CNC service, **total landed cost** in India includes more than the part quote:
- Express freight (`DHL`/`FedEx`): typically **`$15–$30`** (`~₹1,400–₹2,800`) for small parcels under 500 g (higher for heavier metal blocks).
- Import duty + IGST (assessed on **parts + shipping combined**): personal-use CNC/3D parts commonly face **~31%–42%** depending on assessed IGST slab.
- Courier customs clearance/disbursement fee: often a flat **`~₹1,070–₹1,100 + 18% GST (~₹1,300)`** per shipment.
- Check local job-shop CNC pricing as a comparison before finalizing international shipping.

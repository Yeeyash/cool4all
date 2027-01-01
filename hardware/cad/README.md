# CAD & CNC Manufacturing Files

This directory holds the native Autodesk Fusion assembly, fabrication-ready STEP (AP214) exports, parametric reference table, and manufacturing specifications for the **custom 2-piece 6061-T6 aluminum water block**.

## Files in This Folder

| Filename | Type | Size | Status | Purpose |
| :--- | :--- | :---: | :---: | :--- |
| [cool4all.f3d](cool4all.f3d) | Autodesk Fusion | `1.67 MB` | **Present** | Native editable source archive containing both water-block components |
| [Waterblock_base.step](Waterblock_base.step) | STEP (AP214) | `1.81 MB` | **Present** | 3-axis CNC upload file — machined base plate with serpentine channels, O-ring groove & modeled threads |
| [Waterblock_lid.step](Waterblock_lid.step) | STEP (AP214) | `0.91 MB` | **Present** | 3-axis CNC upload file — flat sealing lid with counterbores, clamping holes & `G1/8"` BSP ports |
| [parameters.csv](parameters.csv) | CSV | `~4 KB` | **Present** | Dimension table synced to the exported STEP geometry |
| `Waterblock_base_Drawing.pdf` | 2D PDF Drawing | — | `TODO` | Recommended 2D callout drawing (thread depths, finish, general tolerance) for CNC shop |
| `Waterblock_lid_Drawing.pdf` | 2D PDF Drawing | — | `TODO` | Recommended 2D callout drawing (`G1/8"` BSP ports & M3 counterbores) for CNC shop |

## Visual Preview

![Exploded CAD render of Waterblock_lid and Waterblock_base](../../images/cool4all_exploded.png)

| Fusion Assembly X-Ray (`Threads: Modeled`) | Base Plate (Isometric) |
| :---: | :---: |
| ![Fusion translucent assembly showing modeled G1/8 inch threads](../../images/Screenshot%202026-12-30%20015823.png) | ![Fusion isometric view of Waterblock_base](../../images/Screenshot%202026-12-30%20020344.png) |

| Base Plate (Top-Down Orthographic) | Top Lid (Top-Down) |
| :---: | :---: |
| ![Fusion top-down view of Waterblock_base](../../images/Screenshot%202026-12-30%20021005.png) | ![Fusion top-down view of Waterblock_lid](../../images/Screenshot%202026-12-30%20020410.png) |

## As-Exported Geometry Summary *(Verified From STEP Files)*

All values below were read directly from `Waterblock_base.step` and `Waterblock_lid.step` (`ISO-10303-21`, `AUTOMOTIVE_DESIGN AP214`, millimeters, exported via Autodesk Translation Framework `v15.17.0.0`):

| Parameter | `Waterblock_base.step` | `Waterblock_lid.step` |
| :--- | :--- | :--- |
| **Part Envelope** | `64.0 × 56.0 × 12.0 mm` (`X = -30..+34`, `Y = -28..+28`, `R4` corners) | `64.0 × 56.0 × 8.0 mm` (`Z = 12..20`, `R4` corners) |
| **Material** | Aluminum **6061-T6** | Aluminum **6061-T6** |
| **Surface Finish** | **As-Machined** (NO anodizing, especially on bottom thermal face) | **As-Machined** (NO anodizing required) |
| **General Tolerance** | **ISO 2768-m** (medium; typical CNC standard ~±0.125 mm) | **ISO 2768-m** |
| **Internal Pocket & Channels** | `34.0 × 36.0 × 9.0 mm` deep (`3.0 mm` floor); 3 passes (`10 / 9 / 10 mm`), `2× 2.5 mm` ribs (`Y = ±8.5 mm` free ends) | N/A |
| **Internal Fillets** | `R4.0 mm` pocket corners, `R3.0 mm` rib roots, `R1.2 mm` rib ends | N/A |
| **O-Ring Groove** | `41.0 × 43.0 mm` CL (`R6.0 mm` CL corners), `2.7 mm W × 1.5 mm D` (`Z = 10.5..12.0`) | N/A |
| **Lid Fastener Holes** | `4× M3 × 0.5` modeled threads at `(±26.0, ±22.0) mm` | `4× M3` counterbores (`Ø3.4 mm` thru, `Ø6.0 mm` CB × `3.2 mm` deep) at `(±26.0, ±22.0) mm` |
| **Heatsink Clamping Holes** | `2×` modeled `M4` threads (`Ø3.33 / Ø4.11 mm`) at `(±26.0, 0.0) mm` (`52.0 mm` pitch) | `2× Ø4.5 mm` thru clearance holes at `(±26.0, 0.0) mm` |
| **Barb Port Threads** | N/A | `2× G1/8"` BSP (`Ø9.728 mm` major dia) thru-all at `(-12.0, -10.5)` and `(+12.0, +10.5) mm` |
| **Quote ID (PCBWay)** | `TODO` (add after instant quote) | `TODO` (add after instant quote) |
| **Preliminary Cost Est.** | `$22.00` (~`₹2,059`, excl. shipping/duty) | `$16.00` (~`₹1,498`, excl. shipping/duty) |

> **Pre-Order Geometry Check (`TODO`):**
> 1. **X-axis asymmetry (`+4 mm`):** In both exported STEP files, `X` spans `-30.0` to `+34.0 mm` (`64 mm` wide), while the pocket, O-ring groove, lid bolts, and clamping holes are centered on `X = 0` (`13 mm` left edge margin vs `17 mm` right edge margin). Confirm in `cool4all.f3d` whether the extra `4 mm` on `+X` is intentional before ordering CNC machining.
> 2. **Clamping hole spacing:** Clamping holes are integrated inside the main body at `(±26.0, 0.0) mm` (**`52.0 mm` center-to-center**). Double-check against your physical heatsink's clamping hole pitch before quoting.
> 3. **End-mill radius note:** Internal rib ends have **`R1.2 mm`** fillets (`Ø2.4 mm` diameter). A standard `Ø2 mm` end mill cuts them cleanly (verify tool choice doesn't add micro-tooling surcharge vs `R1.5 mm`).

> **Why no anodizing?** Anodizing adds extra cost and forms a thin aluminum oxide layer that acts as a **thermal insulator** right where the `TEC1-12706` Peltier transfers heat across the `3 mm` floor. Leave the mating face **As-Machined** (bare aluminum).

## Recommended 2D PDF Drawing Notes

Attach simple 2D PDF drawings alongside the STEP files so the machinist cannot miss thread types or the thermal face requirement:

- `GENERAL TOLERANCE: ISO 2768-m UNLESS OTHERWISE SPECIFIED.`
- `MATERIAL: ALUMINUM 6061-T6.`
- `FINISH: AS-MACHINED. DO NOT ANODIZE, COAT, OR BEAD-BLAST BOTTOM THERMAL CONTACT FACE (DEBURR EDGES LIGHTLY).`
- `O-RING GROOVE (BASE): 2.7 MM WIDE x 1.5 MM DEEP, BURR-FREE FOR 48x2.0 MM STATIC O-RING SEAL.`
- `THREADS (BASE): 4x M3x0.5 TAPPED AT (±26, ±22) MM; 2x M4x0.7 TAPPED AT (±26, 0) MM.`
- `THREADS (LID): 2x G1/8" BSP THROUGH-ALL AT (-12, -10.5) AND (+12, +10.5) MM.`
- `MARK NON-CRITICAL DIMENSIONS AT STANDARD TOLERANCE TO AVOID EXTRA INSPECTION COST.`

## PCBWay CNC Instant-Quote Settings

When uploading `Waterblock_base.step` and `Waterblock_lid.step` to PCBWay's CNC Machining quote form:

1. **Quantity:** `1` each (`Waterblock_base` + `Waterblock_lid`).
2. **Material:** `Aluminum` → `6061-T6`.
3. **Surface Finish:** `As machined` (no anodizing, no bead blasting).
4. **Threads / Tapped Holes:** Select **"Yes, there are threads/tapped holes"** on **both** parts:
   - Base: `4× M3×0.5` lid holes + `2× M4×0.7` center clamping holes
   - Lid: `2× G1/8"` BSP barb ports (locked in CAD)
5. **Tight Tolerance:** Select standard (`ISO 2768-m` / no tight-tolerance upcharge needed).
6. **2D Drawing:** Upload the corresponding PDF drawing for thread verification.
7. **Shipping / Landed Cost Reminder:** International express shipping (DHL/FedEx), customs duty + IGST, and courier clearance fees often match or exceed the CNC part quote for small orders. See [docs/02-bom-and-sourcing.md](../../docs/02-bom-and-sourcing.md) for the breakdown before ordering.

## Companion Off-the-Shelf Hardware

| Item | Spec | Qty | Purpose |
| :--- | :--- | :---: | :--- |
| O-Ring | `48 mm ID × 2.0 mm CS`, 70A NBR or silicone | 1 | Static seal (`25.0%` compression, `+0.39%` mean stretch, `77.6%` gland fill) |
| Lid Bolts | `M3 × 12 mm` Socket Head Cap Screws (SS 304, ISO 4762) | 4 | Clamps lid over O-ring (`7.2 mm` thread engagement into base) |
| Hose Barbs | `G1/8"` BSP male to `6 mm` barb, brass | 2 | Pairs with `6 mm ID` silicone tubing + PTFE thread tape |

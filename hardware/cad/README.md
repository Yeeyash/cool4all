# CAD & CNC Manufacturing Files

This directory holds the parametric definition, native CAD sources, fabrication-ready STEP exports, and 2D engineering drawings for the **custom 2-piece 6061-T6 aluminum water block**.

> **Honest status note:** Native `.f3d` files, `.step` binaries, and 2D `.pdf` drawings are **not yet committed** to this repository. Do not upload placeholder binaries. Follow [docs/03-cad-and-cnc-guide.md](../../docs/03-cad-and-cnc-guide.md) to generate them from [parameters.csv](parameters.csv), verify fit against your physical heatsink and brass barbs, and drop the exported files into this folder.

## Expected Files in This Folder

| Filename | Type | Status | Purpose |
| :--- | :--- | :--- | :--- |
| [parameters.csv](parameters.csv) | CSV | Present | Parametric dimension table for Autodesk Fusion (`Modify → Change Parameters`) |
| `WaterBlock_Base.step` | STEP (AP214/AP203) | `TODO` | 3-axis CNC upload file — machined base plate with serpentine channels & O-ring groove |
| `WaterBlock_Lid.step` | STEP (AP214/AP203) | `TODO` | 3-axis CNC upload file — flat sealing lid with counterbores & barb ports |
| `WaterBlock_Assembly.f3d` | Autodesk Fusion | `TODO` | Native editable source containing both components and user parameters |
| `WaterBlock_Base_Drawing.pdf` | 2D PDF Drawing | `TODO` | Thread depth, flatness/finish callout, and general tolerance sheet for CNC machinist |
| `WaterBlock_Lid_Drawing.pdf` | 2D PDF Drawing | `TODO` | Exact barb thread callout (`G1/8"` **or** `M8x1.25`) and counterbore drawing |

## Pre-Export Measurement Checklist (`TODO`)

Before locking geometry and requesting a CNC quote, measure and update these three entries in [parameters.csv](parameters.csv):

1. **`Heatsink_Pitch`** (`TODO`): Center-to-center spacing between the 2 clamping screw holes on your extruded hot-side heatsink (typically `68–80 mm`).
2. **`Clamp_Hole_Dia`** (`TODO`): Outer diameter of the 2 clamping screws (or plastic washer sleeve) + `0.5 mm` clearance (typically `4.5 mm` for M4).
3. **`Port_Thread`** (`TODO`): Lock **one** thread standard matching your purchased brass hose barbs before exporting:
   - `G1/8"` (1/8" BSP parallel pipe thread, `8.8 mm` tap drill), **or**
   - `M8 × 1.25` ISO metric thread (`6.8 mm` tap drill).

## CNC Manufacturing Specification Sheet

| Parameter | `WaterBlock_Base.step` | `WaterBlock_Lid.step` |
| :--- | :--- | :--- |
| **Part Envelope** | `56 × 56 × 12 mm` body + dual `6 mm` side clamping tabs | `56 × 56 × 8 mm` flat plate |
| **Material** | Aluminum **6061-T6** | Aluminum **6061-T6** |
| **Surface Finish** | **As-Machined** (NO anodizing, especially on bottom thermal contact face) | **As-Machined** (NO anodizing required) |
| **General Tolerance** | **ISO 2768-m** (medium; typical CNC standard ~±0.125 mm) | **ISO 2768-m** |
| **Internal Corner Fillets** | `R2.5 mm` inside channel corners; `R1.5 mm` on baffle rib ends | N/A |
| **Tapped Holes / Threads** | `4× M3 × 0.5`, depth `8 mm` at `(±23.5, ±23.5 mm)` | `2× G1/8" BSP` **or** `2× M8 × 1.25` through-all at `(-13, -12)` and `(+13, +12)` (`TODO` lock) |
| **Other Features** | `36 × 36 × 9 mm` 3-pass pocket (10 mm channels, 3 mm ribs, 3 mm floor); O-ring groove `43×43` CL `R8`, `2.6 W × 1.5 D mm` | `4×` M3 counterbores (`Ø3.4 mm` through, `Ø6.0 mm` CB × `3.2 mm` deep) |
| **CNC Setup Notes** | Single-sided 3-axis milling + tapping (flat bottom face avoids flip-side op) | Single-sided 3-axis milling + counterboring + tapping |
| **Quote ID (PCBWay)** | `TODO` (add after instant quote) | `TODO` (add after instant quote) |
| **Preliminary Cost Est.** | `$22.00` (~`₹2,059`, excl. shipping/duty) | `$16.00` (~`₹1,498`, excl. shipping/duty) |

> **Why no anodizing?** Anodizing adds extra cost and forms a thin aluminum oxide layer that acts as a **thermal insulator** right where the `TEC1-12706` Peltier transfers heat across the `3 mm` floor. Leave the mating face **As-Machined** (bare aluminum).

## Recommended 2D PDF Drawing Notes

Attach simple 2D PDF drawings alongside the STEP files so the machinist cannot miss thread types or the thermal face requirement:

- `GENERAL TOLERANCE: ISO 2768-m UNLESS OTHERWISE SPECIFIED.`
- `MATERIAL: ALUMINUM 6061-T6.`
- `FINISH: AS-MACHINED. DO NOT ANODIZE, COAT, OR BEAD-BLAST BOTTOM THERMAL CONTACT FACE (DEBURR EDGES LIGHTLY).`
- `O-RING GROOVE (BASE): 2.6 MM WIDE x 1.5 MM DEEP, BURR-FREE FOR 48x2.0 MM STATIC O-RING SEAL.`
- `THREADS (BASE): 4x M3x0.5 TAPPED, 8 MM MIN THREAD DEPTH.`
- `THREADS (LID): 2x [G1/8" BSP  OR  M8x1.25] THROUGH-ALL — CONFIRM ONE BEFORE RELEASE.`
- `MARK NON-CRITICAL DIMENSIONS AT STANDARD TOLERANCE TO AVOID EXTRA INSPECTION COST.`

## PCBWay CNC Instant-Quote Settings

When uploading `WaterBlock_Base.step` and `WaterBlock_Lid.step` to PCBWay's CNC Machining quote form:

1. **Quantity:** `1` each (`WaterBlock_Base` + `WaterBlock_Lid`).
2. **Material:** `Aluminum` → `6061-T6`.
3. **Surface Finish:** `As machined` (no anodizing, no bead blasting).
4. **Threads / Tapped Holes:** Select **"Yes, there are threads/tapped holes"** on **both** parts:
   - Base: `4× M3×0.5` (8 mm depth)
   - Lid: `2× G1/8"` **or** `2× M8×1.25` (match your locked local brass barbs)
5. **Tight Tolerance:** Select standard (`ISO 2768-m` / no tight-tolerance upcharge needed).
6. **2D Drawing:** Upload the corresponding PDF drawing for thread verification.
7. **Shipping / Landed Cost Reminder:** International express shipping (DHL/FedEx), customs duty + IGST, and courier clearance fees often match or exceed the CNC part quote for small orders. See [docs/02-bom-and-sourcing.md](../../docs/02-bom-and-sourcing.md) for the breakdown before ordering.

## Companion Off-the-Shelf Hardware

| Item | Spec | Qty | Purpose |
| :--- | :--- | :--- | :--- |
| O-Ring | `48 mm ID × 2.0 mm CS`, 70A NBR or silicone | 1 | Static perimeter seal (`25.0%` compression, `+0.75%` stretch, `80.6%` gland fill) |
| Lid Bolts | `M3 × 12 mm` Socket Head Cap Screws (SS 304, ISO 4762) | 4 | Clamps lid over O-ring (`12 mm - (8 - 3.2) = 7.2 mm` thread engagement into base) |
| Hose Barbs | `G1/8"` **or** `M8 × 1.25` male to `6 mm` barb, brass | 2 | Pairs with `6 mm ID` silicone tubing + PTFE thread tape |

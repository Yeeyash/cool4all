# 03 — CAD & CNC Machining Guide

> **CAD files are now uploaded:** Download the ready-to-edit [cool4all.f3d](../hardware/cad/cool4all.f3d) and AP214 exports [Waterblock_base.step](../hardware/cad/Waterblock_base.step) / [Waterblock_lid.step](../hardware/cad/Waterblock_lid.step) directly from `hardware/cad/`. The step-by-step walkthrough below documents the initial parametric modeling baseline (`56×56 mm` draft); see [hardware/cad/README.md](../hardware/cad/README.md) and [hardware/cad/parameters.csv](../hardware/cad/parameters.csv) for exact as-exported dimensions (`64×56 mm` body, `52 mm` integrated clamp holes, and locked `G1/8"` BSP barb ports).

See also: [hardware/cad/parameters.csv](../hardware/cad/parameters.csv) and [hardware/cad/README.md](../hardware/cad/README.md).

![Exploded render of the finished 2-piece CNC aluminum water block](../images/cool4all_exploded.png)

| Fusion Assembly View (Base + Translucent Lid) | Base Channels (Isometric) | Lid Top View (`G1/8"` Ports) |
| :---: | :---: | :---: |
| ![Fusion assembly view showing Waterblock_lid over Waterblock_base](../images/Screenshot%202026-12-30%20015823.png) | ![Isometric view of Waterblock_base serpentine channels](../images/Screenshot%202026-12-30%20020344.png) | ![Top view of Waterblock_lid](../images/Screenshot%202026-12-30%20020410.png) |

## Pre-Modeling Caliper Checklist (`TODO`)

Measure these **three real-world values** before finalizing the CAD so the machined block bolts straight onto your kit with zero drilling:

1. **`Heatsink_Pitch` (`TODO`):** Center-to-center spacing between the 2 clamping screw holes on your large extruded heatsink (typically `68–80 mm`).
2. **`Clamp_Hole_Dia` (`TODO`):** Outer diameter of the 2 clamping screws—or the shoulder of the black plastic insulating washers—plus `0.5 mm` clearance (typically `4.5 mm` for M4 screws).
3. **`Port_Thread` (`TODO`):** Buy your two brass hose barbs (`6 mm` tail for `6 mm` ID silicone tubing) **first**, and check which thread you actually received:
   - **`G1/8"` (1/8" BSP parallel pipe thread)** → **`8.8 mm` tap drill**, *or*
   - **`M8 × 1.25` ISO metric thread** → **`6.8 mm` tap drill**.

> **Warning — Do not mix thread standards!** A `G1/8"` BSP barb has `28 TPI` (`~9.7 mm` OD) and will **not** thread into an `M8 × 1.25` (`8.0 mm` OD) hole. Lock one standard in `parameters.csv` and your 2D PDF drawing before sending files to CNC.

## Target Geometry Summary (`40 × 40 mm` Peltier)

| Feature | Dimension | Engineering Rationale |
| :--- | :--- | :--- |
| Overall body (Base & Lid) | `56 × 56 mm` (`R4` outer corners) | Centers the `40 × 40 mm` Peltier with perimeter space for O-ring & M3 bolts |
| Base / Lid thickness | `12 mm` Base / `8 mm` Lid | `3 mm` thermal floor under channels; `8 mm` gives full barb thread depth |
| Side clamping ears | `6 mm` thick (flush with bottom) | Lets stock clamping screws reach the heatsink threads cleanly; single-sided milling |
| Water pocket & channels | `36 × 36 mm`, `9 mm` deep (`2× 3 mm` ribs) | Three `10 mm`-wide serpentine passes for low pressure drop |
| Internal fillets | `R2.5 mm` corners / `R1.5 mm` rib ends | Allows standard CNC end mills without costly micro-tooling |
| O-ring groove | `43 × 43 mm` CL (`R8`), `2.6 W × 1.5 D mm` | `25.0%` compression, `+0.75%` mean stretch, `80.6%` gland fill (`48×2` O-ring) |
| Lid screws | `4× M3×0.5`, `8 mm` deep at `(±23.5, ±23.5)` | Clears both O-ring groove and brass barb hex wrench swing |
| Barb port centers | `(-13, -12)` and `(+13, +12)` mm | Opens over Channel 1 start & Channel 3 end (`~35 mm` diagonal spacing) |

---

## Step-by-Step Autodesk Fusion Modeling

### Step 1 — Set Up Parameters & Separate Components
1. Open a new design → **`Modify → Change Parameters`**.
2. Create user parameters from [hardware/cad/parameters.csv](../hardware/cad/parameters.csv), especially your caliper-measured `Heatsink_Pitch` and `Clamp_Hole_Dia`.
3. Create **two separate components** (`Assemble → New Component`):
   - `WaterBlock_Base`
   - `WaterBlock_Lid`
   *(Keeping them as separate components lets you export two independent `.step` files cleanly.)*
4. Activate `WaterBlock_Base`.

### Step 2 — Model the Base Plate & Side Clamping Tabs
1. Create a sketch on the **XY (bottom)** plane.
2. Draw a `56 × 56 mm` Center Rectangle at the origin; fillet all four corners to `4 mm`.
3. On the same sketch, add two horizontal mounting ears extending left and right along the X-axis with circles at `X = -Heatsink_Pitch/2` and `X = +Heatsink_Pitch/2` (`Ø = Clamp_Hole_Dia`, outer ear radius `7 mm`).
4. Extrude the main `56 × 56 mm` body upward **`12 mm`**.
5. Re-enable sketch visibility and extrude the two side mounting ears upward **`6 mm`** (`Operation: Join`).
- *Verify:* Bottom face is completely flat (`zero` flip-side machining needed).

### Step 3 — Cut the 3-Pass Serpentine Water Channels
1. Sketch on the **top face** of `WaterBlock_Base`.
2. Draw a `36 × 36 mm` Center Rectangle at the origin.
3. Add **two vertical baffle ribs** (`3 mm` wide × `27 mm` long):
   - **Rib 1:** `X = -8 mm` to `-5 mm`, from bottom edge `Y = -18 mm` up to `Y = +9 mm`.
   - **Rib 2:** `X = +5 mm` to `+8 mm`, from top edge `Y = +18 mm` down to `Y = -9 mm`.
4. Extrude (**Cut**) the open S-channel region downward **`-9 mm`**, leaving the two ribs standing and a **`3 mm` solid thermal floor**.
5. Apply **`Modify → Fillet`**:
   - **`2.5 mm`** on every vertical inside corner of the pocket/channels.
   - **`1.5 mm`** on the free ends of both baffle ribs.
- *Verify:* Three `10 mm`-wide passes form a smooth, continuous S-path with rounded inside corners.

### Step 4 — Cut the O-Ring Groove & Tap 4× M3 Holes
1. Sketch on the **top face** of `WaterBlock_Base`.
2. Draw a `43 × 43 mm` Center Rectangle at the origin, fillet all four corners to **`8 mm`**.
3. Use **`Modify → Offset`** twice: **`+1.3 mm`** outward and **`-1.3 mm`** inward to create a **`2.6 mm`-wide** closed track.
4. Extrude (**Cut**) that closed track downward **`-1.5 mm`**.
5. Sketch 4 points at `(±23.5 mm, ±23.5 mm)`.
6. Use **`Create → Hole`**: `Simple`, `Tapped`, `ISO Metric Profile`, **`M3 × 0.5`**, depth **`8 mm`**, check **`Modeled`**.
- *Verify:* At least `2 mm` of solid aluminum separates the O-ring track from both the water pocket and the four corner M3 holes.

### Step 5 — Build the Matching Top Lid
1. Activate **`WaterBlock_Lid`**.
2. Sketch on the top face of the base plate; press **`P` (Project)** to capture the `56 × 56 mm` outer perimeter and the 4 M3 hole centers.
3. Extrude the `56 × 56 mm` profile upward **`8 mm`** (`Operation: New Body`).
4. Use **`Create → Hole`** on the 4 projected centers: **Counterbore** clearance for M3 SHCS — **`Ø3.4 mm` through**, **`Ø6.0 mm` counterbore**, **`3.2 mm` counterbore depth**.
- *Verify:* Toggling base visibility shows the lid seated flush with aligned bolt pockets.

### Step 6 — Add the Two Threaded Hose Barb Ports
1. Sketch on the **top face** of `WaterBlock_Lid` and place 2 points diagonally at **`(-13, -12)` mm** and **`(+13, +12)` mm**.
2. Use **`Create → Hole` (`Through All`, `Tapped`, `Modeled` checked)** matching your locked brass barbs:
   - **`ISO Pipe Thread G1/8`** (`8.8 mm` tap drill), *or*
   - **`ISO Metric M8 × 1.25`** (`6.8 mm` tap drill).
- *Verify:* Run **`Inspect → Section Analysis`** across both ports—neither hole should clip an internal baffle rib or the O-ring groove.

### Step 7 — O-Ring & Fastener Pairing Check

| Pairing | Computed Check | Result |
| :--- | :--- | :--- |
| `48 × 2.0 mm` O-ring in `43×43` `R8` groove (`2.6 W × 1.5 D`) | Centerline perimeter `158.27 mm` vs mean O-ring circumference `157.08 mm` | `+0.75%` stretch (ideal static range) |
| Compression ratio | `(2.0 - 1.5) / 2.0` | **`25.0%`** squeeze |
| Gland cross-section fill | `π × 1.0² / (2.6 × 1.5)` | **`80.6%`** fill (room for rubber expansion) |
| `M3 × 12 mm` SHCS through `8 mm` lid (`3.2 mm` CB) | `12 - (8 - 3.2) = 7.2 mm` | Fits inside `8 mm` tapped depth with `0.8 mm` margin |

## STEP Export & CNC Release Checklist

- [x] `G1/8"` BSP barb port thread locked in `Waterblock_lid.step`.
- [x] Exported `hardware/cad/Waterblock_base.step` (`1.81 MB`, AP214).
- [x] Exported `hardware/cad/Waterblock_lid.step` (`0.91 MB`, AP214).
- [x] Saved native Fusion archive `hardware/cad/cool4all.f3d` (`1.67 MB`).
- [ ] **Verify `X`-axis symmetry** (`X = -30..+34 mm`, `+4 mm` extra wall on `+X`) in `cool4all.f3d`.
- [ ] **Verify `Heatsink_Pitch` (`52.0 mm`)** against physical heatsink clamping holes.
- [ ] Run **`Inspect → Interference`** in Fusion (`0` interferences expected).
- [ ] Export 2D PDF drawings calling out `Aluminum 6061-T6`, `As-Machined (NO Anodizing)`, `ISO 2768-m`, and exact tapped threads (`4× M3×0.5`, `2× M4×0.7`, `2× G1/8"` BSP).
- [ ] Upload STEP + 2D PDF to CNC instant quote using settings in [hardware/cad/README.md](../hardware/cad/README.md).

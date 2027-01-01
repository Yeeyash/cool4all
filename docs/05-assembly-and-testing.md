# 05 — Assembly & Testing

Two build tracks are documented here so you can validate cooling **today** with zero machining (**Track A: `v0`**), then upgrade to the sealed CNC water block (**Track B: `v1`**).

> **Before starting:** Complete the 3-second Peltier polarity test and confirm your pump power option in [04 — Electrical Wiring & Safety](04-electrical-wiring-and-safety.md).

![Actual hardware components ready for assembly](../images/IMG_80602.jpg)

---

## Shared Cooling Stack Assembly (Both Tracks)

1. **Stick the white foam gasket:** Peel/cut out the `40 × 40 mm` center window from the white closed-cell foam sheet. Stick it flat onto the smooth back of the large hot-side heatsink, aligning the 2 clamping screw holes.
2. **Apply thermal paste (hot side):** Spread a **paper-thin, even layer** of `GD66` thermal paste onto the Peltier's **HOT** side and seat it flat inside the foam window on the large heatsink.
3. **Mount fan and finger guard:** Screw the `12V` axial fan and chrome wire guard onto the finned side of the large heatsink using the 4 outer screws. Verify airflow points **INTO the heatsink fins** (check the arrow printed on the fan frame).

*(Remember: never crank down the 2 clamping screws hard—tighten both **evenly and snugly** to avoid cracking the ceramic Peltier plate.)*

---

## Track A — `v0` No-Water-Block Submerged-Fin Test Rig *(Built & Tested)*

Use this track for an immediate bench test using the **small cold-side finned heatsink** included in typical Peltier kits.

| Heatsink Sandwich Alignment | Completed Bedside Prototype Test |
| :---: | :---: |
| ![Side profile aligning large heatsink, TEC1-12706 Peltier, and small cold heatsink](../images/v0-heatsink-sandwich.jpg) | ![v0 prototype powered beside mattress with cooling coil and black reservoir container](../images/v0-bedside-test-setup.jpg) |

*(Tip from the `v0` build: measuring the small heatsink base and using a soldering iron to melt/cut a snug rectangular opening works cleanly on thin polypropylene container lids—ventilate the room while doing so.)*

1. **Paste cold side:** Spread a thin even layer of `GD66` paste on the Peltier's **COLD** face and seat the small heatsink flat-side down (fins facing up).
2. **Install insulating washers:** Place the **2 black plastic insulating washers** under the heads of the 2 long clamping screws before threading them through the small heatsink into the large heatsink. Tighten evenly until snug.
3. **Cut reservoir lid slot:** Cut a snug rectangular opening in the `1.0L–1.5L` polypropylene container lid sized for the small heatsink fins to pass down inside while the foam gasket and large heatsink rest flat on top.
4. **Dip ONLY the fins:** Fill the container with water so **only the aluminum fins** are submerged. Keep water well below the lid so the Peltier plate, foam seam, and wires stay **100% dry**. Seal the lid seam with PVC electrical tape to block splashes.
5. **Drop in Pump 1:** Place the pump fully submerged on the tank floor (never run dry). Leave the front center **intake** clear. Push the clear silicone tube onto the `~7.5 mm` OD **side outlet**. Aim the **warm return tube** directly across the submerged cold fins so water moves continuously over them.

---

## Track B — `v1` Sealed Custom CNC Water Block Build

Use this track once [Waterblock_base.step](../hardware/cad/Waterblock_base.step) and [Waterblock_lid.step](../hardware/cad/Waterblock_lid.step) have been machined and inspected.

![Exploded CAD view of the 2-piece CNC aluminum water block](../images/cool4all_exploded.png)

### Step 1 — Assemble & Seal the CNC Water Block (Dry, Off-Stack)
1. **Deburr & inspect:** Wipe inside the `10 mm` serpentine channels and O-ring groove clean of any metal chips or oil. Confirm the bottom Peltier mating face is **bare As-Machined aluminum** (no anodizing, no scratches).
2. **Seat the O-ring:** Lightly press the **`48 mm ID × 2.0 mm CS` NBR/silicone O-ring** into the `2.7 × 1.5 mm` groove. Verify it lies flat all the way around with zero twisting or pinching.
3. **Bolt the lid down:** Set `Waterblock_lid` onto `Waterblock_base` and install the **`4× M3 × 12 mm` SS 304 socket-head screws** in a **criss-cross pattern**, tightening evenly until the lid seats metal-to-metal.
4. **Install brass hose barbs:** Wrap **3–5 clockwise turns of PTFE thread seal tape** onto the male threads of both **`G1/8"` BSP** brass barbs. Hand-thread carefully to avoid cross-threading into aluminum, then snug lightly with a wrench (do not over-torque).
5. **Push on silicone tubing:** Slide `6 mm` ID silicone tubing onto both `6 mm` barb tails (add zip ties or small hose clamps for overnight peace of mind).

### Step 2 — Mandatory Leak Test BEFORE Any Electronics!
1. Place the assembled water block on **dry paper towels** away from the SMPS, fan, and Peltier.
2. Submerge Pump 1 in the reservoir, attach the supply/return tubing to the block, and power the pump at `5V` for **15–30 minutes**.
3. Inspect the O-ring seam, both brass barb threads, and all silicone tubing push-fits closely. Dry paper towels must stay **completely dry**. Fix any weeping before proceeding.

### Step 3 — Mount Block onto the Cooling Stack
1. Spread a paper-thin, even layer of `GD66` thermal paste onto the Peltier's **COLD** face.
2. Seat the flat bottom face of `WaterBlock_Base` onto the Peltier with the **`6 mm` side clamping ears** aligned over the heatsink holes.
3. Thread the 2 long clamping screws through the ears **using the 2 black plastic insulating washers** to block thermal shorting from the cold block back to the hot heatsink. Tighten both evenly until snug.
4. Double-check the white foam gasket seals cleanly around the `40 × 40 mm` Peltier perimeter.

---

## Tank Height Leveling & Air-Bubble Priming (Critical!)

Micro `3V–6V DC` pumps have only **`40–110 cm` max lift**. Poor placement causes silent stalls:

1. **Level the tank with the mattress:** Place the insulated `1.0L–1.5L` reservoir on a **bedside table or stool roughly level with the mattress** — **never on the floor**.
2. **Prime out air bubbles first:** Lay the mattress tubing flat and run the pump until a **steady, bubble-free stream** flows out the return end into the tank.
3. **Avoid kinks:** Coil the `~8–10 m` tubing in gentle wide loops across the sleeping area without sharp folds or heavy pinches.

---

## 3-Stage Verification Test Checklist

Keep the **VMG Gold SMPS elevated and dry** away from the tank before powering on.

- [x] **Stage 1 — 2-Minute Dry Bench Test *(Track A verified: fan spins, hot side warms, cold side cools with visible condensation)*:**
  Power on SMPS. Fan spins immediately; large heatsink warms up within ~1 minute; cold side turns noticeably cool. *(If cold side gets hot, power off immediately—Peltier polarity is reversed!)*
- [ ] **Stage 2 — 15-Minute Insulated Tank Test *(no mattress coil load — quantitative log `TBD`)*:**
  Run pump + Peltier circulating through `1.0L–1.5L` insulated water. Log ambient and tank water temperatures using [data/test_log_template.csv](../data/test_log_template.csv). Verify SMPS stays only mildly warm and zero leaks/drips appear.
- [ ] **Stage 3 — Full Mattress Loop Test *(Track A assembled & powered; quantitative `°C` / overnight test `TBD`)*:**
  Attach full mattress coil, purge air bubbles, inspect every joint for leaks/condensation, and lie on the pad to evaluate comfort and record steady-state temperatures.

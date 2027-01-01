# 04 — Electrical Wiring & Safety

> **CRITICAL MAINS & WATER WARNING**
> This build connects **230V AC household mains** to exposed screw terminals on a metal SMPS right beside a water-cooled loop. Always **unplug from the wall** before wiring, adjusting screws, inspecting the Peltier, or reaching into the reservoir tank. Keep the SMPS **elevated and completely dry** away from tubing and splashes.

### Actual Hardware Reference (SMPS Terminals & Unlabelled DC Pumps)
![Actual hardware layout showing VMG Gold 12V 10A SMPS AC 3-screw and DC 4-screw terminals alongside the two unlabelled white 3V-6V DC micro submersible pumps](../images/IMG_80602.jpg)

### Illustrated Wiring Schematic
![Complete AC-to-DC electrical wiring diagram](../hardware/diagrams/electrical-wiring-diagram.svg)

---

## 1. SMPS Terminal Identification (VMG Gold 12V 10A / 120W)

Verify the markings printed on your exact enclosure before attaching any wire:

| Terminal Block | Screw Count | Marking | Connects To | Danger Level |
| :--- | :---: | :--- | :--- | :--- |
| **AC Input Side** *(may have plastic cover)* | **3 screws** | **`L`**, **`N`**, **`⏚` (Earth)** | 3-pin wall mains cord (`230V AC 50 Hz`) | **HIGH VOLTAGE (LETHAL)** |
| **DC Output Side** | **4 screws** | **`+V`**, **`+V`**, **`-V`**, **`-V`** | `12V DC` loads (`TEC1-12706`, fan, optional `LM2596`) | Low voltage, high current (`10A`) |

**Never connect the wall cord to the 4-screw DC output side.** Doing so will destroy the SMPS immediately and trip your breaker.

### 12V Load Budget
- `TEC1-12706` Peltier: `~6.0 A` (`~60–72 W`)
- Axial cooling fan: `~0.25–0.30 A` (`~3–4 W`)
- Optional `LM2596` + `5V` pump: `~0.1–0.2 A` input draw
- **Total:** `~6.3–6.5 A` (**~65% of the `10 A` rated capacity**, leaving safe thermal headroom for continuous overnight runs)

---

## 2. Indian 3-Pin 6A Plug & AC Cord Color Matching

Wire color depends on whether you use a **DIY 3-pin plug cord** or a **pre-molded cord**:

| Terminal | DIY 3-Pin Plug (3-Wire Cord) | Pre-Molded Cord | Position Inside Open 3-Pin Plug *(big pin at top)* |
| :--- | :--- | :--- | :--- |
| **`L` (Live)** | **Red** | **Brown** | **Right pin** (`L`) |
| **`N` (Neutral)** | **Black** | **Blue** | **Left pin** (`N`) |
| **`⏚` (Earth)** | **Green** | **Green / Green-Yellow** | **Top big pin** (`⏚`) |

*(If wiring outside India, follow your local national wiring code and voltage rating; verify continuity with a multimeter before powering on.)*

### Mains Termination Checklist (Unplugged!)
- [ ] Outer cable jacket is clamped under the internal **strain-relief cord grip** inside the 3-pin plug.
- [ ] Copper strands are twisted tightly — **zero stray strands** able to bridge neighboring screws.
- [ ] Each screw is tightened down firmly; give each wire a **gentle tug test** to verify it cannot pull out.
- [ ] Close the terminal cover before plugging into the wall, and **never touch the AC terminals while powered**.

---

## 3. Fan Lead Preparation & Mandatory 3-Second Peltier Polarity Test

1. **Prep the fan wires:** Snip off the small white 2-pin connector at the end of the cooling fan's red/black wires and strip `~1 cm` of insulation.
2. **Run a 3-second dry polarity test (before thermal paste!):**
   - Printed text on a `TEC1-12706` is *usually* the cold side, but budget batches occasionally reverse polarity.
   - With the SMPS **unplugged**, connect Peltier **Red (`+`) → `+V`** and **Black (`–`) → `-V`**.
   - Plug in for **2–3 seconds MAX** while pinching the flat faces between two fingers, then **immediately unplug**.
   - Mark the **cold face** with a permanent marker (`COLD`).
   - *Never run a bare Peltier without a heatsink for more than 3 seconds—the hot side will spike past `100 °C` and damage internal solder joints.*
3. **Final 12V DC output wiring (still unplugged):**
   - Peltier **Red (`+`)** → one **`+V`** screw
   - Fan **Red (`+`)** → second **`+V`** screw
   - Peltier **Black (`–`)** → one **`-V`** screw
   - Fan **Black (`–`)** → second **`-V`** screw

---

## 4. CRITICAL PUMP WARNING — Read Before Wiring

> **STOP — NEVER connect the unlabelled white mini submersible pump directly to:**
> 1. **A 230V AC wall socket** — Even if a shopkeeper appeared to plug it in during a counter demo, an unlabelled white cylinder with thin bare red/black wires is a **`3V–6V DC` micro motor** (sometimes listed online as `6–9V DC`). Connecting bare DC wires to `230V AC` destroys the motor instantly, trips your breaker, and **electrifies the water in your tank**.
> 2. **Directly to the `12V` SMPS rail** (1 pump, or 2 in parallel) — `12V` is **double its voltage rating**. It will spin loudly, overheat, burn out rapidly, and if it shorts internally, the `10A` SMPS can melt the thin pump leads.

*(If you ever buy a true `220V–240V AC` pump, it will have a molded wall plug, thick double-insulated cord, and printed voltage/wattage markings on the housing—and high-wattage `15W–18W` AC pumps dump too much heat to cool with one Peltier.)*

### Safe Ways to Power the `3V–6V DC` Mini Pump (Comparison)

| Method | Voltage at Pump | Extra Parts Needed | Pros | Caveats / Risks | Verdict |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Option A: `LM2596` Buck Converter** *(SMPS `12V` → `5.0V`)* | `5.0V DC` | `1× LM2596` (~₹80 / `$0.85`) | Single wall plug; safe continuous voltage; keeps Pump 2 as spare | **Must dial trimpot to `5.0V` with a multimeter BEFORE connecting the pump** | **Recommended** |
| **Option B: Spare `5V` USB Charger / Power Bank** | `5.0V DC` | Old USB cable (cut & strip) | Zero extra cost; quiet; safe current limit; keeps Pump 2 as spare | Uses a second plug/bank; ignore green/white data wires; keep splice dry | **Best Zero-Cost Test** |
| **Option C: 2× Identical Pumps in Series on `12V` SMPS** | `~6V DC` each *(ideal case)* | None | Zero extra parts on single `12V` SMPS | **Stall/imbalance risk:** if one pump clogs, stalls, or runs dry, the other can see **`8V–12V`** and burn out. Both stop if one fails. Adds `~2–3W` total heat. | **Temporary Test Only** *(do not run unattended overnight)* |
| **Direct `12V` (1 pump or parallel)** | `12V DC` | — | — | Over-volts motor; fire/melt risk on internal short | **UNSAFE — Do Not Use** |
| **Direct `230V AC` Wall Socket** | `230V AC` | — | — | Instant destruction + lethal electrocution hazard in water | **NEVER DO THIS** |

### Quick Step-by-Step for Option A (`LM2596`) & Option B (`5V USB`)

- **Option A (`LM2596`):** Connect SMPS `+V/-V` → `LM2596 IN+/IN-`. Power on briefly with **no pump attached**, measure `OUT+/OUT-` with a multimeter, and turn the brass potentiometer until it reads **`5.0V`**. Unplug, then connect `OUT+ → Pump Red` and `OUT- → Pump Black`. Keep the board dry in an enclosure away from splashes.
- **Option B (`5V USB`):** Cut the phone-side plug off an unused USB cable, strip the jacket, and connect **USB Red (`+5V`) → Pump Red (`+`)** and **USB Black (`GND`) → Pump Black (`–`)**. Cap/tape off the unused green and white data wires. Wrap splices with PVC tape and keep joints **outside and above** the water tank.

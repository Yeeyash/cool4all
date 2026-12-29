# 07 — Troubleshooting & FAQ

Quick diagnostic table for the most common bench-test and overnight issues. Always **unplug the SMPS from the wall** before rewiring or touching terminals.

| Symptom | Likely Cause | Fix | How to Verify |
| :--- | :--- | :--- | :--- |
| **Cold side gets HOT** *(and heatsink cools)* | Peltier polarity reversed or mounted upside-down | Unplug immediately. Swap Peltier Red/Black on `+V`/`-V` (or flip module so verified `COLD` face touches cold block/heatsink). | Run 2-min test: large finned heatsink turns warm, cold block/fins turn cool. |
| **No water flow / weak trickle** | Airlock in silicone coil or tank placed too low | Raise reservoir tank to **mattress height** (`40–110 cm` pump lift limit). Lay tubing flat and prime until steady, bubble-free stream returns. | Watch uninterrupted flow stream discharging into reservoir. |
| **Pump hums / stalls or stops** | Dry run, clogged front intake, or kinked tube | Submerge pump completely; check front center intake is clear; remove sharp folds in `6 mm` ID coil. | Intake pulls freely; gentle flow resumes at `5V`. |
| **High head loss (hard to push water)** | Narrow restriction / too-long tubing / tight coil | Keep tubing loops wide and kink-free; shorten excess coil length; switch from narrow generic block to wide `10 mm` CNC channels. | Measure flow returning to tank at mattress height. |
| **Water warms instead of cooling** | Pump waste heat too high, poor hot-side airflow, or uninsulated tank | Confirm pump is `~1W` (`3V–6V DC`), NOT a `15W–18W` AC pump. Verify fan blows **INTO** fins, thermal paste is thin/even, foam gasket is seated, and tank is wrapped. | Stage 2 idle tank drops below ambient within 15–30 min. |
| **Condensation / water droplets** | Cold aluminum surface below room dew point (humid air) | Wrap exposed cold block sides/tubing fittings with closed-cell foam insulation. Avoid running bare cold fins over electronics (`v0` risk). | Exposed surfaces stay dry during 1-hour steady run. |
| **Tiny weeping at water block seam / barbs** | Pinched O-ring, loose M3 bolts, or missing PTFE tape | Unplug & drain. Re-seat `48×2` O-ring flat; torque `4× M3×12` bolts evenly criss-cross; apply `3–5` clockwise turns of PTFE tape to barb threads. | 30-min dry paper-towel leak test shows zero wetness. |
| **SMPS shuts off / fan doesn't spin / gets very hot** | Loose screw terminal, short circuit, or swapped AC/DC terminals | Unplug immediately. Confirm 3-pin cord is on **3-screw (`L`/`N`/`⏚`)** side, DC loads on **4-screw (`+V`/`-V`)** side, zero stray copper strands, and fan blades aren't blocked. | SMPS stays mildly warm at `~6.3A` load; fan spins cleanly on startup. |
| **Pump died quickly or wires got hot** | Connected single `3V–6V` pump straight to `12V` SMPS (or `230V AC`) | Replace pump and power strictly via **`LM2596` set to `5.0V`**, **spare `5V` USB charger**, or (temporarily) two identical pumps in series. | Multimeter reads `5.0V` across pump supply before attaching pump. |

---

## Quick FAQ

**Q: Can I plug the unlabelled white mini pump straight into the wall?**
**No.** An unlabelled white cylindrical pump with thin bare red/black wires is a **`3V–6V DC`** motor. Plugging it into `230V AC` destroys it instantly and electrifies your water.

**Q: Why is the hot-side heatsink warm (`40–55 °C`)? Is it failing?**
No—that is normal steady-state equilibrium while rejecting `~80–100 W` of Peltier + pumped heat into room air. If it becomes too hot to touch briefly or keeps climbing past `60 °C+`, check fan direction, thermal paste thickness, and clamping pressure.

**Q: Can I run two pumps in series on `12V` overnight?**
Avoid unattended overnight use in series. While both pumps stay identical and submerged, each sees `~6V`, but if one clogs, stalls, or runs dry, the voltage split shifts and the other pump can receive **`8V–12V`** and burn out. Use an `LM2596` buck at `5.0V` or a spare `5V` USB charger for overnight reliability.

**Q: Do I need an extension box or can I plug the SMPS straight into a wall socket?**
Plugging the earthed 3-pin `6A` cord directly into a wall socket is completely fine, provided the SMPS sits elevated, ventilated, and completely dry away from the reservoir.

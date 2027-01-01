# 06 — Benchmarks & Test Logs

> **Honest reporting policy:** **Qualitative power-on testing for `v0` is complete** (see milestone log below), but **no quantitative digital thermometer or multimeter CSV runs have been recorded yet**. **Expected Design Targets** remain theoretical ranges; **Measured Test Data (`°C` / `V` / `A`)** stays explicitly `TBD` until sensor logs are committed.

---

## Completed `v0` Prototype Milestones *(Qualitative — Verified From Build Footage)*

| Milestone | Track | Verified Outcome | Quantitative Sensors |
| :--- | :---: | :--- | :---: |
| **M1 — 2-Minute Dry Power-On Test** | `v0` | **Passed** — fan spun immediately, hot-side heatsink warmed up, cold-side heatsink cooled rapidly and formed **visible condensation** | `TBD` (no probe used) |
| **M2 — Reservoir Lid & Water Loop Assembly** | `v0` | **Passed** — reservoir lid cut/melted to seat cold fins, tubing routed across mattress, pumps submerged & powered alongside VMG Gold SMPS | `TBD` (no probe used) |

| M1 Dry Condensation Close-Up | M2 Bedside Prototype Floor Test |
| :---: | :---: |
| ![Macro close-up of cold-side heatsink condensation during 2-minute dry test](../images/v0-condensation-closeup.jpg) | ![Completed v0 prototype powered next to mattress with clear silicone coil](../images/v0-bedside-test-setup.jpg) |

*(Note: raw build videos are kept offline and not committed to the repository. For sustained overnight runs, keep the SMPS elevated off the floor away from water and raise the reservoir closer to mattress height.)*

---

## Expected Design Targets *(Theoretical — Not Measured Data)*

Assuming a **`26 °C` ambient room**, **`1.0L–1.5L` insulated reservoir**, and a single `~1 W` `3V–6V DC` pump:

| Test Stage | Target ΔT Below Ambient | Illustrative Temp *(26 °C Room)* | Notes |
| :--- | :---: | :---: | :--- |
| **Stage 1: Dry bench test** *(bare small heatsink in air)* | `10 °C – 18 °C` | `8 °C – 16 °C` | Minimal load; confirms Peltier polarity & thermal stack |
| **Stage 2: Idle insulated tank** *(1.0L–1.5L, 30–60 min)* | `4 °C – 7 °C` | `19 °C – 22 °C` | No body heat load; wrap tank in foam/towel |
| **Stage 3: Loaded mattress loop** *(person lying on pad)* | `2 °C – 4 °C` | `22 °C – 24 °C` | Noticeably cool vs. uncooled mattress (`33 °C–36 °C` skin pocket) |

*Note: Sealed CNC block (`v1`) aims toward the stronger end of the loaded range (`~3 °C–5 °C` theoretical best-case depending on insulation, ambient humidity, tubing length, and pump heat dump).*

---

## Measured Test Data (`TBD` — Ready to Fill)

Replace `TBD` cells only with actual sensor-recorded readings (digital probe thermometer, multimeter `V` and `A`). Do **not** estimate or fill missing fields.

| Date / Run ID | Track (`v0` / `v1`) | Ambient (`°C`) | Reservoir Start → Steady (`°C`) | Block Out (`°C`) | Bed Surface (`°C`) | Steady ΔT (`°C`) | SMPS (`V` / `A`) | Pump Power & Tubing Length | Status / Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `RUN-001` | `v0` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | Qualitative M1/M2 done; probe log pending |
| `RUN-002` | `v1` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | Pending CNC fab |
| `RUN-003` | `v1` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | Pending CNC fab |

---

## Logging Schema

Copy [data/test_log_template.csv](../data/test_log_template.csv) (for example, to `data/run_001_v0.csv`) and append one row every 2–5 minutes during a run.

```text
timestamp_iso,stage,ambient_c,reservoir_c,block_out_c,bed_surface_c,voltage_v,current_a,notes
```

| Column | Type / Unit | Description |
| :--- | :--- | :--- |
| `timestamp_iso` | ISO-8601 string | e.g., `2026-12-30T22:15:00` |
| `stage` | Text | `dry_bench`, `idle_tank`, or `loaded_mattress` |
| `ambient_c` | Float (`°C`) | Room air temperature near intake |
| `reservoir_c` | Float (`°C`) | Submerged water temperature inside reservoir |
| `block_out_c` | Float (`°C`) | Water outlet temperature (blank if `v0`) |
| `bed_surface_c` | Float (`°C`) | Surface/pad probe under contact area (blank if idle) |
| `voltage_v` | Float (`V`) | Measured DC voltage across SMPS output |
| `current_a` | Float (`A`) | Measured total DC current draw |
| `notes` | Text | Tank volume, tubing length, pump option (`LM2596`/`USB`/`series`), air bubbles, condensation |

## Plotting Real Logs

Once you have a populated CSV, plot **ΔT below ambient** and sensor curves over time using [tools/plot_thermal_log.py](../tools/plot_thermal_log.py):

```bash
pip install -r tools/requirements.txt
python tools/plot_thermal_log.py data/run_001_v0.csv --output plots/run_001_v0.png
```

# 01 — Overview & Physics

## Why Commercial Active Cooling Beds Cost Thousands

Commercial water-cooled mattress systems package compressor or dual-Peltier chillers, brushless continuous-duty pumps, custom molded silicone toppers, PID control electronics, quiet enclosures, sensors, and consumer retail margins. That pushes typical commercial units into the hundreds or thousands of dollars.

**Cool4All** strips the problem back to first-principles heat transfer using off-the-shelf components and one accessible 2-piece CNC aluminum part—targeting an estimated total BOM of **$68.15 (~₹6,379)** (or **$30.15 / ~₹2,822** without the custom CNC water block for the `v0` submerged-fin test rig).

## Why a Small 2 °C–4 °C Water Drop Feels Much Colder

On an uncooled mattress, trapped body heat warms the surface under your back up to roughly **33 °C–36 °C**.

Water pulls heat away roughly **25× faster than air**. Even if a single `TEC1-12706` only holds the circulating water **2 °C–4 °C below room temperature** under body load (e.g., **22 °C–24 °C** in a 26 °C room), skin-to-tube heat transfer feels drastically cooler than stale trapped air—enough to eliminate that hot, sweaty pocket without needing ice-cold water or risking heavy bed condensation.

*(Note: A `TEC1-12706` datasheet's `65 °C–68 °C` maximum ΔT applies only at **zero heat load** in a lab test. Under real mattress heat load, expect roughly **20 W–30 W** net cooling in the `v0` submerged-fin rig and roughly **25 W–35 W** with a sealed aluminum cold block.)*

## Why the Hot Side Doesn't Burn Out With a Small Heatsink

A bare `TEC1-12706` concentrates heat into a `40 × 40 mm` (`16 cm²`) ceramic face. Because still air is a poor conductor, an uncooled hot side spikes past `100 °C–140 °C` almost immediately and damages internal solder joints.

Two mechanisms keep it stable at **~40 °C–55 °C** steady-state equilibrium:

1. **Surface Area Multiplier:** A finned extruded aluminum heatsink spreads heat over **10×–20×** more surface area than the bare ceramic plate.
2. **Forced Convection:** The 12V axial fan continually strips warmed air off the fins and replaces it with room air. Total rejected waste heat (`Peltier electrical draw + pumped cold-side load`) is roughly **80 W–100 W**—comparable to a standard desktop CPU cooler.

## Three Thermal & Hydraulic Tradeoffs Driving the v1 Design

### 1. Submerged Bare Fins (`v0`) vs. Sealed Cold Block (`v1`)

The `v0` test rig dips the small cold-side aluminum heatsink fins straight into an open/slotted water container. It works for a zero-machining proof of concept, but has real downsides:
- Electronics, foam seam, and live wiring sit directly above water—increasing splash and condensation risk.
- Return water must be aimed directly across the fins to avoid stagnant warm zones.
- Heat transfer efficiency is slightly lower than forced flow across a sealed internal cold plate.

A sealed **2-piece CNC aluminum water block (`v1`)** separates the water loop completely from the Peltier electrical stack and directs every drop of water across the `3 mm` cold floor.

### 2. The Submerged Pump Heat-Dump Trap

Every electrical watt consumed by a **submerged** pump motor turns straight into heat inside the chilled water reservoir. Against a single Peltier yielding **~20 W–35 W** of net cooling:

| Pump Type | Typical Power | Impact on Single-Peltier Cooling |
| :--- | :---: | :--- |
| **3V–6V DC micro submersible pump** *(used here)* | `~0.5–1.5 W` (`~1 W` typ.) | Negligible heat dump (~3–5% of cooling capacity) |
| **12V DC hobby/inline pump** | `~4–6 W` | Consumes ~15–25% of cooling capacity |
| **3W–5W 220V AC aquarium pump** | `~3–5 W` | Acceptable heat load, but adds AC shock-leakage risk underwater |
| **15W–18W AC cooler/aquarium pump** | `~15–18 W` | Nearly cancels out the Peltier—water barely cools or actually warms up |

### 3. Why Wide 10 mm CNC Channels Beat Narrow Generic Blocks

Many cheap off-the-shelf `40 × 40 mm` aluminum water blocks use narrow internal passages designed for pressurized PC loops or heavy pumps. With a tiny `3V–6V DC` micro pump (only **40–110 cm max lift**), narrow channels create excessive hydraulic head loss—either stalling the flow or forcing an upgrade to a **15 W–18 W pump** that dumps its heat right back into the chilled loop.

The **Cool4All v1 CNC water block** solves both constraints at once:
- **3-pass serpentine pocket (`36 × 36 mm`, `9 mm` deep)** divided by two `3 mm` baffle ribs yields **three `10 mm`-wide channels**.
- **Rounded `R2.5 mm` inside corners** and **`R1.5 mm` rib-end fillets** reduce both dead-zone eddies and CNC milling cost.
- **`3 mm` solid As-Machined 6061-T6 floor** maximizes conduction from the `40 × 40 mm` Peltier face without the insulating oxide layer of anodizing.

```mermaid
flowchart LR
    A["~1W 3V-6V DC Pump\n(Low Head, Low Heat Dump)"] --> B["Wide 10 mm Serpentine\n6061-T6 CNC Channels"]
    B --> C["Steady Flow Across\n3 mm Un-Anodized Floor"]
    C --> D["Mattress Silicone Coil\n(~25x Faster Heat Transfer vs Air)"]
    D --> E["Insulated 1.0-1.5 L Tank\n(Thermal Buffer)"]
    E --> A
```

See [hydronic-flow-and-stack.svg](../hardware/diagrams/hydronic-flow-and-stack.svg) for the full loop and cooling-stack cross-section.

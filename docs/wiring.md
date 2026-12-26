# Wiring

> [!CAUTION]
> Read [SAFETY.md](../SAFETY.md) first. The ring works at 2.5–4 kV, which can be lethal. This is an experimental design.

![Wiring](../drawings/GoldenTorus_sheet4_wiring_300dpi.png)

## The ring

- **Ring A** joins the *inner* end of face A of every coil. **Ring B** joins the *outer* end of face B.
- Between neighbouring coils there is one 220 pF capacitor in ring A and one in ring B: **24 in total**.
- Each coil bridges the two rings, giving 12 H-shaped cells in a closed circle.

## The feed

| From | Through | To |
|---|---|---|
| Supply (+) | R1, 10 MΩ | round electrode **and** coil 4, ring B (**4B**) |
| Supply (−) | R2, 10 MΩ | pointed electrode **and** coil 1, ring A (**1A**) |

**One safety bleeder, 47 or 68 MΩ, connects across the feed, from 4B to 1A.**

The gap connects straight across the two feeds, with leads **under 10 cm**. R1 and R2 stay on the supply side, at least 5 cm from the gap.

How it works: the 24 capacitors charge slowly through R1 and R2. When the gap breaks down, it joins 1A and 4B and the stored charge rushes through the ring. When the spark goes out, the ring rings freely. R1 and R2 are so large that the supply hardly loads it.

No separate storage capacitor is needed. **The ring's own capacitors are the store.**

## Why coil 1 to coil 4

[`simulation/spark_transient.py`](../simulation/spark_transient.py) compares the options. All values are computed for a 4 kV spark that goes out quickly. They scale in proportion to the firing voltage:

| Feed | Highest coil voltage | Voltage per capacitor | Share in n = 0 | Share in n = 1 |
|---|---|---|---|---|
| **1A – 4B (90°)** | **2.7 kV** | **1.33 kV** | **41 %** | **29 %** |
| 1A – 4A (90°, same ring) | 2.4 kV | 1.33 kV | 0 % | 35 % |
| 1A – 7B (180°) | 2.1 kV | 0.80 kV | 44 % | 0 % |
| 1A – 3B (60°) | 3.4 kV | 2.00 kV | 37 % | 39 % |
| 1A – 2B (30°) | 4.7 kV | 4.00 kV | 31 % | 40 % |

- Crossing **from ring A to ring B** drives n = 0, in which all coils swing together: the toroidal mode. A feed within one ring does not drive it at all.
- The **90° step** drives n = 0 and n = 1 together, cancels n = 2 and n = 6, and keeps every capacitor at two thirds of its rating or less.
- The longer the spark lasts, the more energy moves into the other modes. A quickly extinguished spark keeps the toroidal share high.
- One gap gives a pattern symmetric about the line between coils 1 and 4, so it stands still. A **rotating** pattern needs a second feed a quarter period later. That is a later experiment.

## Supply settings

The spark gap fires at **2.5–4 kV**. The supply is adjustable from 1 to 10 kV, and its setting determines the spark rate. Computed with [`simulation/charging.py`](../simulation/charging.py):

| Gap fires at | Energy per spark | Supply for 50 / 100 / 200 sparks per second, 47 MΩ bleeder | The same, 68 MΩ |
|---|---|---|---|
| 2.5 kV | 0.64 mJ | 3.6 / 3.7 / 4.3 kV | 3.2 / 3.4 / 4.1 kV |
| 3.0 kV | 0.93 mJ | 4.3 / 4.4 / 5.2 kV | 3.9 / 4.1 / 4.9 kV |
| 3.5 kV | 1.26 mJ | 5.0 / 5.2 / 6.1 kV | 4.5 / 4.7 / 5.7 kV |
| 4.0 kV | 1.64 mJ | 5.7 / 5.9 / 6.9 kV | 5.2 / 5.4 / 6.5 kV |

The supply's scale is approximate. Measure the ring with a high-voltage probe.

## The spark gap

- Two **2.4 mm tungsten TIG rods**, pure (green) or lanthanated (gold, blue). No thoriated rods (red).
- Pointed electrode on the negative side, rounded one on the positive side.
- Polypropylene holder, with at least 15–20 mm of bare rod between the arc and the plastic.
- **Gap 0.8–1.2 mm, firing at 2.5–4 kV.** Start at 0.8 mm. Electrode shape and air decide the exact voltage. If the ring passes 4 kV without a spark, turn the supply down, switch off, discharge and narrow the gap.

## Grounding

The ring floats. Do not assume that either supply output is isolated from mains earth: measure it with the unit unplugged. Never connect an earthed oscilloscope to the ring.

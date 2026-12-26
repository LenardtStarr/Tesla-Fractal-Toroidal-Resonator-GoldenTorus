# Wiring

> [!CAUTION]
> Read [SAFETY.md](../SAFETY.md) first. The supply is set to 3 kV or less, which can still be lethal.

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

[`simulation/spark_transient.py`](../simulation/spark_transient.py) compares the options. All values are computed for a 2.25 kV spark that goes out quickly. They scale in proportion to the firing voltage:

| Feed | Highest coil voltage | Voltage per capacitor | Share in n = 0 | Share in n = 1 |
|---|---|---|---|---|
| **1A – 4B (90°)** | **1.5 kV** | **750 V** | **41 %** | **29 %** |
| 1A – 4A (90°, same ring) | 1.3 kV | 750 V | 0 % | 35 % |
| 1A – 7B (180°) | 1.2 kV | 450 V | 45 % | 0 % |
| 1A – 3B (60°) | 1.9 kV | 1125 V | 37 % | 39 % |
| 1A – 2B (30°) | 2.7 kV | 2250 V | 31 % | 41 % |

- Crossing **from ring A to ring B** drives n = 0, in which all coils swing together: the toroidal mode. A feed within one ring does not drive it at all.
- The **90° step** drives n = 0 and n = 1 together, cancels n = 2 and n = 6, and keeps every capacitor below half its rating.
- The longer the spark lasts, the more energy moves into the other modes. A quickly extinguished spark keeps the toroidal share high.
- One gap gives a pattern symmetric about the line between coils 1 and 4, so it stands still. A **rotating** pattern needs a second feed a quarter period later. That is a later experiment.

## Staying below 3 kV

The supply is adjustable from 1 to 10 kV and is **set to 3 kV or less**. The ring then cannot charge above 3 kV. Its scale is approximate, so find the 3 kV position with a high-voltage probe and mark it.

At a supply setting of 3 kV, computed with [`simulation/charging.py`](../simulation/charging.py):

| Bleeder | Ring charges to | Sparks per second with the gap firing at 1.75 kV | at 2.0 kV |
|---|---|---|---|
| 47 MΩ | 2.10 kV | 195 | 115 |
| 68 MΩ | 2.32 kV | 224 | 158 |

A lower supply setting gives a lower spark rate. One spark at 2.0 kV releases about 0.4 mJ.

## The spark gap

- Two **2.4 mm tungsten TIG rods**, pure (green) or lanthanated (gold, blue). No thoriated rods (red).
- Pointed electrode on the negative side, rounded one on the positive side.
- Polypropylene holder, with at least 15–20 mm of bare rod between the arc and the plastic.
- **Start at 0.3 mm** and open in 0.05 mm steps until it fires at about 2.0 kV. Shape and air decide the exact distance. If it does not fire at a supply setting of 3 kV, switch off, discharge and narrow the gap.

## Grounding

The ring floats. Do not assume that either supply output is isolated from mains earth: measure it with the unit unplugged. Never connect an earthed oscilloscope to the ring.

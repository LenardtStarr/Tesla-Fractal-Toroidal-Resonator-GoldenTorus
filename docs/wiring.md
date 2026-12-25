# Wiring

> [!CAUTION]
> Read [SAFETY.md](../SAFETY.md) first. The supply reaches 10 kV and the ring up to 3 kV.

![Wiring](../drawings/GoldenTorus_sheet4_wiring_300dpi.png)

## The ring

- **Ring A** joins the *inner* end of face A of every coil. **Ring B** joins the *outer* end of face B.
- Between neighbouring coils there is one 220 pF capacitor in ring A and one in ring B: **24 in total**.
- Every capacitor has its own **15 MΩ bleed resistor** in parallel.
- Each coil bridges the two rings, giving 12 H-shaped cells in a closed circle.

## The feed

| From | Through | To |
|---|---|---|
| Supply (+) | R1, 22 MΩ | round electrode **and** coil 4, ring B (**4B**) |
| Supply (−) | R2, 22 MΩ | pointed electrode **and** coil 1, ring A (**1A**) |

The gap connects straight across the two feeds, with leads **under 10 cm**. R1 and R2 stay on the supply side, at least 5 cm from the gap.

How it works: the 24 capacitors charge slowly through R1 and R2. When the gap breaks down, it joins 1A and 4B and the stored charge rushes through the ring. When the spark goes out, the ring rings freely. R1 and R2 are so large that the supply hardly loads it.

No separate storage capacitor is needed. **The ring's own capacitors are the store.**

## Why coil 1 to coil 4

[`simulation/spark_transient.py`](../simulation/spark_transient.py) compares the options. All values are computed for a 2.25 kV spark that goes out quickly:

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

## How 3 kV is enforced

R1 + R2 and the bleeds form a voltage divider. With the supply at its full 10 kV and a gap that never fires, the ring settles at **2.77 kV** ([`simulation/charging.py`](../simulation/charging.py)). This holds only while all the bleeds are intact. One open bleed in the short arc between coils 1 and 4 raises it to about 3.2 kV, so measure the feed resistance before every session: **about 17 MΩ**.

| Gap fires at | Energy | Supply setting for 50 / 100 / 200 sparks per second |
|---|---|---|
| 2.00 kV | 0.41 mJ | 7.2 / 7.4 / 8.4 kV |
| **2.25 kV** | **0.52 mJ** | **8.1 / 8.3 / 9.4 kV** |
| 2.40 kV | 0.59 mJ | 8.7 / 8.8 kV / not reached |

The supply is unregulated, so treat its scale as approximate and set it by measuring the ring.

## The spark gap

- Two **2.4 mm tungsten TIG rods**, pure (green) or lanthanated (gold, blue). No thoriated rods (red).
- Pointed electrode on the negative side, rounded one on the positive side.
- Polypropylene holder, with at least 15–20 mm of bare rod between the arc and the plastic.
- **Start at 0.3 mm** and open in 0.05 mm steps until it fires at 2.0–2.4 kV. Shape and air decide the exact distance. If the gap is too wide it simply does not fire, and the ring stays at or below 2.77 kV.

## Grounding

The ring floats. Do not assume that either supply output is isolated from mains earth: measure it with the unit unplugged. Never connect an earthed oscilloscope to the ring.

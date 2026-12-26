# Wiring

> [!CAUTION]
> Read [SAFETY.md](../SAFETY.md) first. The supply reaches 10 kV and the ring up to 3 kV.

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

## Staying below 3 kV

**No component holds the ring at 3 kV.** The limit is kept by the supply setting and by the spark gap firing below it. Values from [`simulation/charging.py`](../simulation/charging.py), computed:

| Bleeder | Supply setting that gives 3.0 kV when the gap does not fire | Ring voltage if the supply is turned to 10 kV and the gap does not fire |
|---|---|---|
| 47 MΩ | 4.3 kV | **7.0 kV** |
| 68 MΩ | 3.9 kV | **7.7 kV** |

- **Never set the supply above 3.8 kV.** At 7 kV and more, the capacitors near the feed exceed their 2000 V rating.
- If the bleeder is open or missing, the ring rises to the full supply voltage.
- The supply is unregulated and its scale is approximate. Measure the ring with a high-voltage probe.

| Gap fires at | Energy | Supply for 50 / 100 / 200 sparks per second, 47 MΩ | The same, 68 MΩ |
|---|---|---|---|
| 2.00 kV | 0.41 mJ | 2.9 / 2.9 / 3.5 kV | 2.6 / 2.7 / 3.3 kV |
| **2.25 kV** | **0.52 mJ** | **3.2 / 3.3 / 3.9 kV** | **2.9 / 3.0 / 3.7 kV** |
| 2.40 kV | 0.59 mJ | 3.4 / 3.5 / 4.2 kV | 3.1 / 3.3 / 3.9 kV |

Settings above 3.8 kV are shown for completeness only: use a lower spark rate instead.

## The spark gap

- Two **2.4 mm tungsten TIG rods**, pure (green) or lanthanated (gold, blue). No thoriated rods (red).
- Pointed electrode on the negative side, rounded one on the positive side.
- Polypropylene holder, with at least 15–20 mm of bare rod between the arc and the plastic.
- **Start at 0.3 mm** and open in 0.05 mm steps until it fires at 2.0–2.4 kV. Shape and air decide the exact distance. **If the gap is too wide it does not fire and the ring keeps rising with the supply setting**, so never turn the supply up to force a spark. Switch off, discharge and narrow the gap.

## Grounding

The ring floats. Do not assume that either supply output is isolated from mains earth: measure it with the unit unplugged. Never connect an earthed oscilloscope to the ring.

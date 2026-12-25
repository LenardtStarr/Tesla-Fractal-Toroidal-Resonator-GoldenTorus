# Parts list

**Work in progress.** For the complete ring of 12 coils. Prices are from hv-experimental.com on 2026-12-25, without shipping. Also available as [CSV](BOM.csv).

## Coils

| Part | Quantity | Notes | Source | € |
|---|---|---|---|---|
| Enamelled copper wire, 1.3 mm nominal (1.40 mm over enamel) | 440 m + leads (about 5.5–6 kg) | 2 × 18.28 m per coil; measure the outside diameter before buying | winding-wire supplier |  |
| Kapton tape, 0.08 mm total thickness | about 7,600 short wraps | one layer, only where the wire sits in a rib groove; width at least 7 mm |  |  |
| Rib v11, nodes 1–9, polypropylene | 108 (12 sets) | about 0.36 kg PP in total | print |  |
| Long spacer v12, polypropylene | 108 | about 0.16 kg PP in total | print |  |
| Dyneema line, 0.3 mm | as needed | optional tie through the spacer slots |  |  |

## Winding aids

| Part | Quantity | Notes | Source | € |
|---|---|---|---|---|
| Cage v11, nodes 1–9, PLA | 9 (1 set) | about 80 g PLA | print |  |
| Short spacer, polypropylene | about 100–200 | reusable | print |  |
| Countersunk wood screws 3.5 × 16 | 18 | two per cage |  |  |

## Ring

| Part | Quantity | Notes | Source | € |
|---|---|---|---|---|
| WIMA FKP 1, 220 pF, 2000 VDC / 700 VAC, PCM 15 | 24 + 2 spare | part no. FKP1U002204B00…; tolerance 5 % preferred, sort 10 % parts by measured value | electronics distributor |  |
| Vishay VR37, 15 MΩ, 1 %, 3500 V | 24 + 4 spare | one across every capacitor; sets the 3 kV limit | electronics distributor |  |

## Supply

| Part | Quantity | Notes | Source | € |
|---|---|---|---|---|
| HVGD-10 high-voltage generator, 1–10 kV, 5 mA | 1 |  | hv-experimental.com | 90 |
| High-voltage resistor 55 kV, 15 W, 22 MΩ (HVR_55KV15W) | 2 | R1 and R2 | hv-experimental.com | 30 |
| High-voltage silicone cable, 40 kV | about 3 m | supply side and crossovers | hv-experimental.com | 15 |

## Spark gap

| Part | Quantity | Notes | Source | € |
|---|---|---|---|---|
| Tungsten TIG rods 2.4 mm, pure (WP) or lanthanated (WL) | 2 + spares | one pointed (−), one rounded (+) | welding supplier |  |
| Polypropylene holder, brass clamps | 1 | design not published yet; ready-made alternative: Adjustable Spark Gap, €35, hv-experimental.com | print |  |

## Safety and measuring

| Part | Quantity | Notes | Source | € |
|---|---|---|---|---|
| High-voltage probe, at least 10 kV DC, 1 GΩ or more | 1 | needed to check the 3 kV limit |  |  |
| Grounded discharge stick with 100 kΩ high-voltage resistor | 1 | see SAFETY.md; the 25 kV, 5 W, 100 kΩ resistor from hv-experimental.com (€7) fits | build | 7 |
| Meter that reads above 20 MΩ | 1 | bleed-resistor check before each session |  |  |
| UV-blocking glasses, hearing protection, insulating mat, emergency stop | 1 set |  |  |  |
| LCR meter, VNA or signal generator, oscilloscope with pickup loop | 1 | low-voltage tests |  |  |

Still missing: the frame for the coils and the mounts for the two capacitor rings.

## Why these parts

- **HVGD-10, not HVGD-30 or HVGD-60.** The ring may never exceed 3 kV. The 30 kV generator *starts* at 3 kV, so it has no usable range here, and a resistor fault would put far more voltage and power on the ring. The 10 kV unit covers the whole range.
- **22 MΩ charging resistors.** With 1 MΩ the ring, only about 200 pF, would recharge far too fast and the gap would tend to arc. With 10 MΩ, 50 and 200 sparks per second would lie almost at the same knob position.
- **A bleed on every capacitor, not one across the feed.** A single bleed cannot empty the capacitors between other coils. The 24 bleeds also set the voltage limit.
- **WIMA FKP 1, 2000 VDC.** With the 1A–4B feed each capacitor sees at most 0.92 kV when the ring is at 2.77 kV. Loss at the ring's frequencies is not specified in the datasheet and needs measuring.
- **Not needed:** 20 kV pulse capacitors (220 nF at 3 kV holds about 1 J, some 2000 times the ring's energy), high-voltage diodes, MOSFET switches, 50 W and 100 W resistors.

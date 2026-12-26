# Test plan

Go in order. Steps 1–3 need no high voltage. Expected values are computed.

## 1. One coil

| Measure | Expected |
|---|---|
| DC resistance | about 0.5 Ω |
| Inductance, LCR meter at 10–100 kHz | 654 µH (681 µH if each of the 36 passes is counted as a full loop) |
| Self-resonance, loosely coupled VNA or signal generator | about 720–740 kHz |
| Q at resonance | not predicted reliably: measure it |

## 2. Two coils, 30° apart

Mutual inductance: **about 111 µH**. This one number carries most of the ring model. If it differs much, every ring frequency must be recomputed.

## 3. Complete ring at low voltage

1. Check that the bleeder is connected across 1A and 4B.
2. Sweep from 200 to 800 kHz at a few volts, feeding 1A–4B. Expected resonances for n = 0 … 6: 604, 543, 445, 381, 346, 328, 322 kHz. With this feed, n = 2 and n = 6 should be weak or absent.
3. Move a small pickup loop around the ring at each resonance and record amplitude and phase. n = 0 should be equal at all 12 coils.

## 4. High voltage without a spark

> [!CAUTION]
> From here on [SAFETY.md](../SAFETY.md) applies in full.

1. Open the gap fully, so that it cannot fire.
2. Before connecting the ring, find the 3 kV position of the supply knob with the probe and mark it. Then raise the supply slowly while measuring the ring with a high-voltage probe of at least 1 GΩ.
3. **Stop at a supply setting of 3 kV.** The ring should then read about 2.1 kV (47 MΩ bleeder) or 2.3 kV (68 MΩ).
4. In the dark, look and listen for corona. There should be none.
5. Switch off and time the decay. Then discharge the ring.

## 5. First spark

1. Set the gap to 0.3 mm and find the firing voltage. Open it step by step until it fires at about 2.0 kV, always switched off and discharged in between.
2. Single sparks first. Record the ring-down with a pickup loop near the ring, not connected to it.
3. Then 50, 100 and 200 sparks per second, a few seconds at a time. Check electrode, resistor and capacitor temperatures after each run, once discharged.

## 6. Experiments

| Question | How | Control |
|---|---|---|
| Which modes does the spark drive? | pickup loops at all 12 coils, spectrum of the ring-down | feed 1A–4A instead: n = 0 should disappear |
| Does the spark leave charge-cluster marks? | polished aluminium, copper and iron foil near the gap, under a microscope | same foil, same energy, gap fed from a plain capacitor |
| What happens at the centre of the bore? | electric and magnetic pickup at mid-height on the axis | same probe outside the ring |
| Does air humidity matter? | log humidity, temperature and firing voltage for every run | repeat on dry and humid days |

Publish null results too.

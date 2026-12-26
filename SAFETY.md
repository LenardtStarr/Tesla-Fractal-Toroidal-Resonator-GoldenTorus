# Safety

**For education and research documentation only.** Nothing here has been certified or reviewed by a safety body. If you have no high-voltage experience, do not power this device without someone who does.

## What can hurt you

| Hazard | Where | Why |
|---|---|---|
| Electric shock | supply, R1 and R2, both rings, all coils, spark gap | up to 10 kV upstream of R1/R2; the ring is meant to stay at or below 3 kV, but **reaches 7–8 kV if the supply is turned up and the gap does not fire** |
| Stored charge | each of the 24 rail capacitors | the single bleeder sits across the feed; it does not prove that every capacitor is empty |
| UV light | spark gap | eye and skin injury, also from reflections |
| Ozone, nitrogen oxides | spark gap | lung irritation |
| Noise | spark gap | repeated impulses at 50–200 per second |
| Fire | spark gap, dust, plastic close to the arc | electrodes get hot; polypropylene burns |
| Radio interference | whole device | can upset medical implants and electronics, and may be illegal outside a shielded room |
| Tungsten and wire dust | grinding electrodes, stripping enamel | do not inhale; avoid thoriated (red-tip) rods, which are radioactive |

At 2.25 kV the ring stores about 0.5 mJ. That is a small amount of energy, but a shock can still make you fall or pull equipment onto yourself. The upstream supply can deliver several milliamps continuously. **Treat every conductor as lethal.** If you add a storage capacitor, the stored energy can become directly lethal. This design does not use one.

## Rules

1. **3 kV is the limit** anywhere on the ring. **No component enforces it: you do, with the supply knob.** Never set the supply above 3.8 kV, and measure the ring with a high-voltage probe. If the bleeder is open or missing, the ring rises to the full supply voltage ([simulation/charging.py](simulation/charging.py)).
2. Never work alone. The second person knows where the switch is and knows CPR.
3. Nobody with a pacemaker, insulin pump or other implant in the room.
4. One hand behind your back near live parts. No rings, watches or necklaces. Dry floor, insulating mat, closed shoes.
5. Everything energised sits inside a barrier that cannot be reached by accident. Children and animals out.
6. A mains switch or emergency stop within reach, away from the device.
7. UV-blocking safety glasses and a shield around the gap. Hearing protection. Window open or extraction on.
8. Nothing flammable nearby. CO₂ extinguisher at hand.
9. Never clip an ordinary oscilloscope or multimeter to the ring. Use a high-voltage probe rated for at least 10 kV DC, or a pickup loop that does not touch anything.
10. Never adjust the gap with the supply on.

## Shutdown and discharge: every time, in this order

1. Turn the supply to minimum and switch it off.
2. **Unplug it.**
3. Wait **1 minute**. With the bleeder intact the feed falls below 50 V in about 0.06 s. The wait does not replace steps 4 to 8.
4. Clip the discharge stick's lead to protective earth.
5. Touch the stick to **both feed points (1A and 4B)**.
6. Touch it to **all 12 junctions of ring A, then all 12 of ring B**. The feeds alone do not prove that the capacitors between them are empty.
7. Go round once more. Capacitors can recover some charge.
8. Leave a grounding clip on both feeds while you work. Remove it only when everyone is clear.

**Discharge stick:** an insulating rod at least 50 cm long, a metal hook, a high-voltage resistor of about 100 kΩ in line, and a flexible lead to earth. Check the lead for continuity before each session.

## Checks before each session

- [ ] Bleeder resistor connected across 1A and 4B and undamaged.
- [ ] Supply knob at minimum before switching on.
- [ ] No damaged enamel, burrs, dust or moisture on coils and spacers.
- [ ] Feeds and coil leads at least 10 mm from each other and from everything else.
- [ ] Electrodes tight, gap set with a feeler gauge.
- [ ] Barrier closed, second person present, protective gear on.

## If someone is shocked

Cut the power first. **Do not touch them until it is off.** Call emergency services (112 in the EU). Start CPR if they are not breathing. Anyone who has had a high-voltage shock needs a medical check, even if they feel fine.

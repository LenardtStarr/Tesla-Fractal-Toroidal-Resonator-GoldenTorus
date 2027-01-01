# Build notes

**Work in progress.** These notes cover what is designed so far. The frame that holds the twelve coils and the mounts for the capacitor rings are not designed yet.

## 1. Print

| Part | Per coil | For 12 coils | Material | Position on the bed |
|---|---|---|---|---|
| [Ribs, nodes 1–9](../hardware/ribs/stl) | 9, one of each | 108 | polypropylene | on the side, number facing up |
| [Long spacer v12](../hardware/spacers/stl/TFTR_spacer_long_v12.stl) | 9 | 108 | polypropylene | flat |
| [Short spacer](../hardware/spacers/stl/TFTR_spacer_short.stl) | as many as you need | reusable | polypropylene | flat |
| [Cages, nodes 1–9](../hardware/cages/stl) | – | one set of 9 | PLA | floor down |

No supports needed for printing. The nine ribs differ slightly, because the spiral crosses each one at a different radius. Match the engraved numbers.

**Print the [grip coupon](../hardware/ribs/stl/TFTR_grip_coupon_v11.stl) first.** It has four grooves per face with a pinch of 0.04, 0.07, 0.10 and 0.13 mm, increasing away from the notch. Choose the one that holds firmly but still seats by finger pressure. The ribs use 0.07; change `PINCH` in the source if your printer needs another value.

## 2. Winding board

1. Print the [face A template](../hardware/cages/template/TFTR_cage_template_v11_4xA4.pdf) at 100 % and check the 100 mm bar with a ruler.
2. Tape the four pages together on the red crosses and fix them to a flat board.
3. Screw each cage to its outline with two 3.5 × 16 mm countersunk screws.
4. Put each rib in the cage with the same number, face A up.

## 3. Wind face A

1. Leave about 25 cm of wire free at the eye. This is the coil's **ring A terminal**.
2. Start at rib 9, in the innermost groove, and wind outwards COUNTER CLOCKWISE - winding direction is a tunning knob for the direction of energy flow - this will impact directly the field vortex behaviour once the machine is operational. Seen from above, go from rib 9 to rib 1, 2, 3 and so on.
3. Between ribs, hold the 2.10 mm gap with short spacers and move them outwards as you go.
4. Finish at rib 9 in the outermost groove. Leave about 40 cm of wire for the crossover.

## 4. Wind face B

1. Turn the coil over. Set the cages out again with the [flipped template](../hardware/cages/template/TFTR_cage_template_v11_4xA4_flipped.pdf).
2. Lay the 9 long spacers radially between the ribs, narrow end towards the eye.
3. Wind from the eye outwards again CLOCKWISE (!). **Seen from this side the spiral runs the other way round.** The grooves guide it.If you do not wind this side clockwise , the coil will end up dead magnetically! I learned this the hard way...
4. Finish at the rim. This end is the coil's **ring B terminal**.
5. Tie the two faces together through the spacer slots with 0.3 mm Dyneema (multistrand fishing line will do well - just make sure is Dyneema - that is poliethylene).Very good dielectric.Very close to polipropylene - reason why we choosed it to permanently fix mechanically the wire inside the rib grooves by weaving it in between wires and spacer(rib).

## 5. Join the two faces

Connect the **outer end of face (conductor) B** to the **inner end of face (conductor) A**. Scrape the enamel, solder, smooth the joint and insulate it. Route the wire from the end of conductor A at the inner bore of the coil to the crossover point and the series connection between conductor A and conductor B, in 1.75 mm PTFE tubing (the one used as filament guide in 3D printers). It carries half the coil voltage.

**Check:** the resistance from terminal to terminal should be about 0.5 Ω. Then measure the inductance. The computed value is about 650 µH; **if you get close to zero, face B is wound or joined the wrong way round.**

## 6. Ring

Follow [wiring.md](wiring.md). Mount all twelve coils vertically spaced 30 degrees the same way round. Keep joints smooth and round, all connections should land close to the equatorial plane of the torus.

## 7. First power-up

Only after the low-voltage steps in the [test plan](test-plan.md), and after reading [SAFETY.md](../SAFETY.md).

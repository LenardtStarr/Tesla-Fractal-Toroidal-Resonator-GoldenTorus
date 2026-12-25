# Geometry

All gaps are **edge to edge**, from wire surface to wire surface. Values come from [`hardware/ribs/rib_spacer_v11.py`](../hardware/ribs/rib_spacer_v11.py) and [`drawings/source/make_drawings.py`](../drawings/source/make_drawings.py).

## The φ frame

| Dimension | Power of φ | Size |
|---|---|---|
| Gap between the two spirals | φ¹ mm | 1.618 mm |
| Clear eye of a coil, inner edge of the first turn | φ³ cm | 42.36 mm |
| Bore of the torus | φ⁶ cm | 179.44 mm |
| Coil diameter, and height of the torus | φ⁷ cm | 290.34 mm |
| Circle of the coil centres | φ⁸ cm | 469.79 mm |
| Overall diameter | φ⁹ cm | 760.13 mm |

Because φ⁶ + φ⁷ = φ⁸ and φ⁷ + φ⁸ = φ⁹, the coils fit exactly between bore and rim. The ratio of major to minor radius is φ. Seen from the centre, one coil spans 63.43° = arctan 2, the angle between neighbouring vertices of an icosahedron.

![Horizontal section](../drawings/GoldenTorus_sheet3_horizontal-section_300dpi.png)

## One coil

| | |
|---|---|
| Wire | enamelled copper, 1.30 mm copper, **1.40 mm over the enamel** (sold as 1.3 mm) |
| Turns per face | 36 wire passes at rib 9, which is 35 full revolutions; 35 passes at ribs 1–8 |
| Turn pitch / gap | 3.50 / 2.10 mm |
| First / last wire centre | R 21.88 / R 144.38 mm |
| Outer edge of the last turn | Ø 290.16 mm |
| Wire per face / per coil | 18.28 / 36.56 m, plus leads |
| Rib | 9 per coil, every 40°, 130.96 mm long, 6.79 mm thick |
| Kapton | 0.08 mm, only on the wire segments that sit in a rib groove |

The two spirals lie exactly on top of each other and turn the same way when seen from the front, so their magnetic fields add. Joining the **outer end of face A to the inner end of face B** puts the same voltage, half the coil voltage, between the faces at every turn.

![Coil](../drawings/GoldenTorus_sheet1_coil_300dpi.png)

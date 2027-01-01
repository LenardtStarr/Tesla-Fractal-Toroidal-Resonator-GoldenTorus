# Hardware

| Folder | Part | Files |
|---|---|---|
| [`ribs/`](ribs) | nine ribs that hold one coil (v11, print-tested), and a grip coupon | [STEP](ribs/step) · [STL](ribs/stl) · [source](ribs/rib_spacer_v11.py) |
| [`cages/`](cages) | nine winding cages, and 1:1 templates for both faces | [STEP](cages/step) · [STL](cages/stl) · [PDF](cages/template) · [source](cages/cage_v11.py) |
| [`spacers/`](spacers) | long spacer v12 and short spacer | [STEP](spacers/step) · [STL](spacers/stl) · [source](spacers/spacers.py) |

Units are millimetres. Quantities are in the [parts list](BOM.md). How to print and use them is in [docs/build.md](../docs/build.md).

To regenerate, install Python with `cadquery` and `matplotlib`, then run the script inside each folder.

Checked on the exported rib, coupon and cage files: every STL is watertight, every STEP is valid, and the outer dimensions match the original v11 files. Only the ribs have been print-tested.

NOTE : The perforated spacer is not decorative - it is meant to be weaved thru (literally) together with the two conductor wires using Dyneema multistrand line (fishing line will do just fine just make sure it is Dyneema = poliethylene - very close to polipropylene as a dielectric).This will keep equal spacing between turns (2.1 mm) , will strengthen mechanically the coil assembly , will constitute a non-rigid ( as in glueing the wires inside the grooves - PP is notoriously difficult to glue - which is actually good - it likes to stick only to itself ) connection allowing the wire to move inside the groove reducing the stress on the ribs when HF current will start flowing.This implies a LOT of work but in the end the effort pays off.You can call this a form of art - coil weaving.Have fun!

Licence: [CERN-OHL-P-2.0](../LICENSE).

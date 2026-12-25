# Hardware

| Folder | Part | Files |
|---|---|---|
| [`ribs/`](ribs) | nine ribs that hold one coil (v11, print-tested), and a grip coupon | [STEP](ribs/step) · [STL](ribs/stl) · [source](ribs/rib_spacer_v11.py) |
| [`cages/`](cages) | nine winding cages, and 1:1 templates for both faces | [STEP](cages/step) · [STL](cages/stl) · [PDF](cages/template) · [source](cages/cage_v11.py) |
| [`spacers/`](spacers) | long spacer v12 and short spacer | [STEP](spacers/step) · [STL](spacers/stl) · [source](spacers/spacers.py) |

Units are millimetres. Quantities are in the [parts list](BOM.md). How to print and use them is in [docs/build.md](../docs/build.md).

To regenerate, install Python with `cadquery` and `matplotlib`, then run the script inside each folder.

Checked on the exported rib, coupon and cage files: every STL is watertight, every STEP is valid, and the outer dimensions match the original v11 files. Only the ribs have been print-tested.

Licence: [CERN-OHL-P-2.0](../LICENSE).

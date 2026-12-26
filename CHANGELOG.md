# Changelog

## 0.1.2 – 2026-12-26

- Operating values set to the design values: spark gap 0.8–1.2 mm, firing at 2.5–4 kV. Supply settings, simulation and sheet 4 updated to match. These replace all earlier voltage figures.
- Repository address updated.

## 0.1.1 – 2026-12-26

**Wiring correction. Do not use the wiring sheet, parts list or voltage settings from 0.1.0.**

- Removed 24 bleed resistors (15 MΩ, one per rail capacitor). They were never part of the design and were published by mistake.
- Charging resistors corrected from 22 MΩ to 10 MΩ. One 47 or 68 MΩ safety bleeder across the main feed.
- Removed the claim that the resistors hold the ring below 3 kV.
- Corrected drawing sheet 4 (rev C), parts list, safety rules, test plan and charging calculation.

## 0.1.0 – 2026-12-25

First version, work in progress.

- 36-turn coil: v11 ribs (print-tested), v11 winding cages, v12 long spacer and short spacer, as STEP, STL and source
- Drawing set rev B: coil, vertical section, horizontal section, wiring
- Ring circuit with 24 rail capacitors
- Coil, charging and spark models
- Parts list, safety rules, build notes and test plan

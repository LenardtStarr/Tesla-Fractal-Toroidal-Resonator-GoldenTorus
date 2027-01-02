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

[Rev C] - 2027-01-02


Added

• Cascade Quadrature Driver (90° Dual-Launcher Architecture): Upgraded the pulsed-power drive from a single biconical launcher to two independent Wide-Kepler φ³ biconical impulse launchers (Ø42.36 mm base OD, 3.20 mm apex bore, 51.8273° half-angle, 18 turns seam-brazed, 0.618 mm coplanar annular iris, Z₀ = 86.56 Ω).
• Master–Slave Quadrature Trigger Link (Δt = 469.5 ns): Added passive T/4 delay synchronization (10 pF : 1000 pF capacitive tap → 469.5 ns 50 Ω delay line → 1:50 ferrite step-up pulse transformer → trigatron pin on Launcher 2, 1.75–1.80 mm gap) to excite a circularly polarized n = 1 traveling wave (532.5 kHz, 31.95 × 10⁶ rpm) alongside the n = 0 BIC mode (591.3 kHz).
• Master Specification Document: Added Cascade Quadrature Driver & Toroidal Mode Synthesis (DOI: 10.5281/zenodo.25834943) documenting LMD circuit ordering, Rev C modal projection shares (41.0% n=0, 28.8% circular n=1, exact n=2, 6 nulls), bore-loading \(A_{\phi }\) physics, and the ±0.2% coil-matching tolerance gate.

Changed

• Pure LMD Single-Lug Diagonal Feeds (A1 → B4 & A4 → B7): Replaced multi-spoke shorting straps with un-bridged 90° single-lug feeds across the parallel equatorial rails, keeping all 24/24 WIMA FKP 1 (220 pF) rail capacitors active and preserving exact C₁₂ (30°) lattice symmetry.
• Parallel Charging & Ballast Schedule: Enforced parallel charging ahead of the primary spark gaps (preventing premature capacitive trickle-firing across the 0.618 mm irises) and standardized each launcher's charging leg on 2 × HVR_55KV15W (10 MΩ, 55 kV, 15 W non-inductive glass-glaze resistors, 20 MΩ per leg).

First version, work in progress.

- 36-turn coil: v11 ribs (print-tested), v11 winding cages, v12 long spacer and short spacer, as STEP, STL and source
- Drawing set rev B: coil, vertical section, horizontal section, wiring
- Ring circuit with 24 rail capacitors
- Coil, charging and spark models
- Parts list, safety rules, build notes and test plan

# The Golden Torus (TFTR): A φ-Locked, Impulse-Pumped Toroidal LMD Resonator

Continuing Tesla’s legacy was and still is a pursuite many avid researchers and enthusiasts alike have tried to achieve.Many have felt throughout time that Tesla held the transformative knowledge that would usher in an age of abundance.Yet many got stuck in the “free energy “ oximoron.

Our argument is that to truly understand Tesla’s science and the ether properly we need to go back to the most ancient science of all : Geometry.Once we start looking at Tesla’s work , his devices , his lectures and patents thru geometric lenses all concepts become clearer – his language gets a proper translation.From this principle we have started to integrate , absorb and research the rich corpus of knowledge acumulated in the last 140 years.We built our understanding on a lineage of thinkers that in our opinion offer the keys to building a new kind of science.

The Golden Torus (TFTR) is an open-hardware magneto-electrodynamic and plasma-vortex testbed engineered around discrete golden-ratio (φ ) fractal self-similarity, series-bifilar flat-spiral dipoles (U.S. Patent 512,340), and unidirectional nanosecond spark-gap impulse excitation.

Rather than functioning as a conventional magnetic transformer, the 12-coil toroidal lattice implements a closed inverted longitudinal magneto-dielectric (LMD) transmission line (series polypropylene film capacitors, shunt self-capacitive bifilar spirals) operating in the 500–700 kHz implosive quasi-static regime. Driven through an original biconical Φ -electrostatic cascade launcher, the apparatus is designed to investigate the anapole condition, non-radiating toroidal eigenmodes, curl-free vector-potential (Aφ) - coupling, Aharonov - Bohm effect, parametric reactance pumping, and electro-acoustic synchronization under strict falsification criteria.

## Key Architectural & Scientific Highlights

- **Exact φ⁶–φ⁹ Recursive Geometry:** Zero-arbitrary-parameter frame locking bore (17.94 cm), spoke diameter (29.03 cm), pitch ring (46.98 cm), and outer boundary (76.01 cm) to R₀/r₀ = φ, achieving simultaneous inner/outer cylinder tangency, icosahedral angular subtense (63.43°), and suppression of rational harmonic mode-locking.
- **Non-Radiating Toroidal Multipoles at 0.6 MHz:** Separates the symmetry-protected Bound State in the Continuum (n = 0 BIC, zero net magnetic dipole moment) from destructive-interference anapole cancellation (p + ikT = 0), projecting a curl-free azimuthal vector potential (28.6 V/kV bore pickup) and a circularly polarized rotating transverse field (38.5 μT/A in n = 1) into a zero-axial-flux bore (Bz ≡ 0).
- **Three-Clock Electro-Acoustic Synchronization:** Locks nanosecond switching transients (~1 ns) and the ~600 kHz copper skin-depth plasma shell (δ ≈ 84 μm) to the conductor’s mechanical acoustic comb and a φ -proportioned fluid-jacket cavity (1004.2 Hz / 1624.8 Hz and 6,025 Hz Bragg mode).
- **Deterministic, Out-of-Sample Validated Model (±1%):** Includes the complete Python simulation suite (model/), reproducing legacy prototype inductance and self-resonance within ±1% without parameter fitting, alongside a full negative-result and anomaly ledger.

________________________________________

## Quick Tour of the Repository

Whether you are a maker with a 3D printer, a Python coder, or a researcher looking into toroidal electrodynamics, jump straight in here:

| Directory / File | What You Will Find Inside |
| --- | --- |
| GoldenTorus_Synthesis_v1.0.0.pdf | The complete 35-page technical synthesis, equations, historical lineage audit (Tesla, Maxwell, Dollard, Russell, Schauberger, Bostick, Shoulders, Fleury, Del Giudice, Kozyrev), and test plan. |
| drawings/ | 4 full engineering sheets (PDF, PNG, SVG): spoke coil, vertical section, horizontal layout, and ring wiring. |
| hardware/ | Ready-to-print 3D CAD files (STEP, STL, and CadQuery source) for the coil ribs (v11), winding cages, and spacers — previewable directly in GitHub's 3D viewer (try Rib Node 9). |
| hardware/BOM.md | Complete Bill of Materials (also available as BOM.csv). |
| simulation/ | Deterministic Python models behind every computed frequency, field map, and parametric threshold (validated within ±1% against the first prototype coil). |
| docs/ | Deep-dive guides on Geometry, Wiring, Build Progress, Current Status, and the Bench Test Plan. |

________________________________________

## The Machine in Numbers

| Parameter | Specification | Notes |
| --- | --- | --- |
| Array Topology | 12 spoke coils (30° pitch) | Closed inverted LMD ladder (24 rail capacitors) |
| φ-Frame Dimensions | 179.44 / 290.34 / 760.13 mm | Inner bore (φ⁶) / Coil (φ⁷) / Outer ring (φ⁹) in cm |
| Spoke Coil Winding | 2 × 36 turns (72 total) | Opposite-handed spirals, series-folded at outer rim |
| Conductor & Clearances | 1.30 mm bare Cu (1.40 mm enameled) | 1.618 mm face-to-face gap · 2.10 mm turn-to-turn gap |
| Rail Capacitors | 24 × 220 pF, 2000 VDC | WIMA FKP1 metallized polypropylene (12 per ring) |
| Single-Coil Baseline | 654 µH / 70 pF / 742 kHz | Computed (Rev C); prototype solver verified to ±1% |
| Ring Mode Comb (n = 0…6) | 604, 543, 445, 381, 346, 328, 322 kHz | Computed (Rev C); n = 0 is the non-radiating BIC mode |
| Pulsed Spark Drive | 0.8–1.2 mm gap · 2.5–4.0 kV | Self-timed relaxation cycle (45–450 Hz) via biconical Φ-launcher |

________________________________________

## Current Build Status

> [!NOTE]
> Active Hardware Build: The 3D-printed polypropylene ribs and spacers have been test-printed and verified (using unpigmented Fiberlogy clear PP filament—avoid colored filaments, as pigments can alter dielectric loss). The full 12-coil ring is currently in fabrication and has not yet been powered or measured as a complete assembly. All full-ring figures are deterministic model predictions awaiting the ordered bench tests in docs/test-plan.md.

________________________________________

## High-Voltage Safety Notice

> [!WARNING]
> Educational & Research Documentation Only — Lethal High Voltage:
> This apparatus operates with a 1–10 kV DC supply and spark-gap discharges at 2.5–4.0 kV. The 24 rail capacitors retain hazardous charge after power-off (the bleeder resistor sits across the feed only), and the spark gap generates UV radiation, ozone/NOx gases, acoustic shock, and strong RF interference.
> Before touching the hardware: Switch off → unplug → wait 60 seconds → short both terminals of every capacitor with a grounded discharge stick → keep grounding clips attached while working. Always wear UV-rated eye protection, ear protection, ensure active ventilation, and work with a second person present. Read SAFETY.md in full before building or energizing anything.

________________________________________

## License & Attribution

This project is open-source and open-hardware—free to download, build, test, and adapt with proper attribution to Bogdan Henegar:

- Hardware & Drawings (hardware/, drawings/): CERN-OHL-P-2.0
- Documentation & Synthesis Paper (*.md, *.pdf, docs/): CC BY 4.0
- Simulation Code (simulation/): MIT

```bibtex
@misc{Henegar2026GoldenTorus,
  author       = {Henegar, Bogdan},
  title        = {The Golden Torus (TFTR): A $\phi$-Locked, Impulse-Pumped Toroidal LMD Resonator},
  year         = {2026},
  publisher    = {GitHub / Zenodo},
  url          = {https://github.com/LenardtStarr/Tesla-Fractal-Toroidal-Resonator-GoldenTorus}
}
```

(Please retain the root NOTICE file in all redistributions and derivative builds.)

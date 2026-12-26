# Tesla Fractal Toroidal Resonator / TFTR-GoldenTorus

> [!CAUTION]
> **These files are for education and research documentation only.** This is not a product, a kit or a safety-approved design.
>
> - The spark gap fires at **2.5–4 kV**, and the adjustable supply (1–10 kV DC) is set above that. This can kill or cause a fatal secondary accident.
> - **Capacitors stay charged after switch-off.** The bleeder resistor sits across the feed only. Never assume that any of the 24 is empty.
> - The spark gap emits **UV light**, **ozone and nitrogen oxides**, loud noise and strong **radio interference**.
>
> **Before touching anything, every time:** switch off → unplug → wait 1 minute → short **both ends of every capacitor** with a grounded discharge stick → leave the grounding clip on while you work.
>
> **Always:** UV-blocking eye protection, hearing protection, ventilation, one hand behind your back, a second person present who can cut the power. Keep away from people with pacemakers or other implants.
>
> Read **[SAFETY.md](SAFETY.md)** in full before building or powering anything. You act at your own risk.

> [!NOTE]
> ## 🚧 Work in progress
> The printed ribs , long spacers have been print-tested in polipropylene (Fiberlogy clear PP filament - stay away from coloured filament - the pigments can affect the conductivity of the PP filament). **The full 12-coil ring has not been built or measured yet.** Electrical values here are computed unless marked *measured*. Build instructions will grow as the device is built. See [docs/status.md](docs/status.md).

An open-hardware fractal toroidal resonator: twelve flat double-spiral coils stand like turbine blades around a ring, joined following a ladder pattern by two rings of capacitors and excited by a spark gap. Each coil applies the principle of Nikola Tesla's US Patent 512,340, *Coil for Electro-Magnets*. The proportions follow powers of the golden ratio φ.

![Vertical section](drawings/GoldenTorus_sheet2_vertical-section_300dpi.png)

*TFTR here means Tesla Fractal Toroidal Resonator.*

## The machine in numbers

| | |
|---|---|
| Coils | 12, one every 30° |
| Bore / coil / overall diameter | 179.44 / 290.34 / 760.13 mm (φ⁶ / φ⁷ / φ⁹ in cm) |
| Each coil | two identical 36-turn spirals, face to face, joined in series |
| Gap between the two spirals | 1.618 mm |
| Gap between turns | 2.10 mm |
| Wire | enamelled copper, sold as 1.3 mm, measures 1.40 mm over the enamel |
| Rail capacitors | 24 × 220 pF, 2000 VDC Wima FKP1 (12 per ring) |
| Coil inductance / self-capacitance | 654 µH / 70 pF *(computed)* |
| Ring modes n = 0 … 6 | 604, 543, 445, 381, 346, 328, 322 kHz *(computed)* |
| Spark gap | 0.8–1.2 mm, firing at 2.5–4 kV |

**Design target:** this is a project meant to research LMD (Longitudinal Magneto-Dielectric) wave propagation using Eric Dollard analog computer model of a transmission line, Viktor Schauberger's implosion science , Tesla's bifilar coil patented in 1894 (patent 512340) as inductive element, Sacred Geometry, fractal distribution and the Golden Ratio aplied to a toroidal array - a predominantly electrostatically charged environment but below corona inception threshold - we aim to generate localized, high-density electron clusters without triggering a conventional, diffuse electrical breakdown (corona discharge or arc) in the surrounding medium - see the work of Kenneth R. Shoulders and others. The frequencies are a result of the geometry, not a target.

## What is here

| Folder | Contents |
|---|---|
| [`drawings/`](drawings) | 4 sheets as PDF, PNG and SVG: coil, vertical section, horizontal section, wiring |
| [`hardware/`](hardware) | ribs (v11), winding cages, spacers as STEP, STL and CadQuery source |
| [`hardware/BOM.md`](hardware/BOM.md) | parts list, also as [CSV](hardware/BOM.csv) |
| [`docs/geometry.md`](docs/geometry.md) | all dimensions and where they come from |
| [`docs/wiring.md`](docs/wiring.md) | the circuit, why it is wired this way, and the supply settings |
| [`docs/build.md`](docs/build.md) | printing, winding and ring assembly so far |
| [`docs/test-plan.md`](docs/test-plan.md) | measurements, from first coil to first spark |
| [`simulation/`](simulation) | Python models behind the computed values |

STL files open directly in GitHub's 3D viewer, for example [rib 9](hardware/ribs/stl/TFTR_rib_node9_v11.stl). STEP files open in FreeCAD, Fusion, SolidWorks and most other CAD programs.

## Licence and credit

Free to download, build, modify and sell, including commercially. **Please credit the project if you use it.**

| Part | Licence |
|---|---|
| Hardware: `hardware/`, `drawings/` | [CERN-OHL-P-2.0](LICENSE) |
| Text: `*.md` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| Python code | [MIT](LICENSES/MIT.txt) |

Suggested credit:

> Based on *Tesla Fractal Toroidal Resonator / TFTR-GoldenTorus* by Bogdan Henegar, https://github.com/LenardtStarr/Tesla-Fractal-Toroidal-Resonator-GoldenTorus

GitHub's **Cite this repository** button gives the same in BibTeX and APA. The notices you must keep are in [NOTICE](NOTICE).

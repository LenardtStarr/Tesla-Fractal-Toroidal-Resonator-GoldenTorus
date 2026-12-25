# Simulation

Everything here is **computed, not measured**. Install with `pip install -r requirements.txt` and run in this order:

| Script | Gives | Output |
|---|---|---|
| [`coil_model.py`](coil_model.py) | inductance, capacitance and ring modes from the geometry | [`coil_model.json`](coil_model.json) |
| [`charging.py`](charging.py) | voltage limit and spark rate from the resistors | printed |
| [`spark_transient.py`](spark_transient.py) | voltages, currents and modes after one spark, for five feeds | [`spark_transient.json`](spark_transient.json) |

## Main results

| | One loop per revolution (35), used here | One loop per wire pass (36) |
|---|---|---|
| Inductance of a coil | 654 µH | 681 µH |
| Self-capacitance | 70.4 pF | 72.5 pF |
| Resonance of a single coil | 742 kHz | 717 kHz |
| Coupling to the next coil | 111 µH | 117 µH |
| Ring, n = 0 | 604 kHz | 581 kHz |
| Ring, n = 1 | 543 kHz | 526 kHz |

The wire passes rib 9 thirty-six times but makes 35 full revolutions. The left column has the true wire length.

## Assumptions

- Turns are treated as circular loops, wires as filaments with a high-frequency self term.
- Capacitance is a two-dimensional solution for the free span, the rib and the spacer, weighted by wire length. Permittivity: enamel 3.5, Kapton 3.4, polypropylene 2.2.
- Coil self-capacitance uses the folded-line form C = C′·l/4.
- For the spark: coil Q 500, arc 3 Ω, lead inductance 100 nH, 3 pF of strays per junction. None of these is measured.
- The spark model treats each coil as one inductance with one capacitance. It says nothing about the first few nanoseconds inside a coil.

Licence: [MIT](../LICENSES/MIT.txt).

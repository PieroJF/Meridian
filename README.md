# Atelier

*Optical metrology & 3D laser scanning — a curated workspace.*

I'm [Piero Flores](https://www.linkedin.com/in/piero-jesus-flores-lopez/) — mechatronics
engineer, MSc Robotics at the University of Birmingham. This repository collects the
shareable layer of my work in non-contact dimensional metrology: foundations, generic
tooling, and results as they clear review.

---

## Current work — MSc thesis (2026)

**Non-contact optical inspection of machined cylindrical parts by laser triangulation
scanning**, with automated pass/fail quality-control reporting.

| | |
|---|---|
| Measurands | Outside diameter, inside diameter, roundness, wall thickness |
| Part class | Machined steel cylinders, bores from 127 mm, OD to 203 mm, length 610 mm |
| Metrological bar | Expanded uncertainty **U(k=2) ≤ 25 µm** against a 254 µm part tolerance — **U/T ≤ 10%** (gauge-capable) |
| Validation | Full **GUM/NIST uncertainty budget** (Type A + Type B → u_c → U = k·u_c) and **Gage R&R** measurement system analysis |

> ⚠️ **Note on scope.** System architecture, design details, CAD and BOM are
> intentionally withheld pending intellectual-property review. What lands here is the
> shareable layer only.

---

## Foundations

Working notes on the physics and statistics this field runs on:

| Document | Covers |
|---|---|
| [Laser triangulation](foundations/laser-triangulation.md) | Operating principle, key sensor specifications, error sources on machined metal surfaces |
| [Measurement uncertainty](foundations/measurement-uncertainty.md) | The GUM chain from raw repeatability to expanded uncertainty, gauge capability, Gage R&R |

## Demos

| Script | What it shows |
|---|---|
| [`demos/circle_fit_monte_carlo.py`](demos/circle_fit_monte_carlo.py) | Least-squares circle fitting on synthetic laser-line profiles of a cylinder cross-section, with Monte Carlo uncertainty propagation to a U(k=2) diameter estimate |

Run it with only NumPy installed:

```bash
python demos/circle_fit_monte_carlo.py
```

---

## Related public work

- [QArm fruit sorting](https://github.com/PieroJF/Robot-qarm-ruit-sorting) — vision-guided pick-and-place, analytical IK, hand-eye calibration (Umeyama SVD)
- [Autonomous navigation on inclined terrain](https://github.com/PieroJF/Autonomous-Navigation-and-3D-Mapping-for-Grass-Cutting-Robots-on-Inclined-Terrains) — OctoMap, ICP, traversability analysis in C
- [FrED Factory assembly cell](https://github.com/PieroJF/Fred-Factory-xArm-robot-assembly-line) — xArm 6 + Siemens PLC + machine vision workcell

---

<sub>Curated and intentional. If it's here, it's meant to be shared.</sub>

# Atelier

*Optical metrology & 3D laser scanning — the shareable layer of an MSc thesis.*

I'm [Piero Flores](https://www.linkedin.com/in/piero-jesus-flores-lopez/) — mechatronics
engineer, MSc Robotics at the University of Birmingham. Atelier is the public, curated
workspace for my thesis work in non-contact dimensional metrology: the physics and
statistics the field runs on, a runnable uncertainty demo, and results as they clear
review. Small on purpose. If it's here, it's meant to be shared.

---

## The thesis, at a glance

**Non-contact optical inspection of machined cylindrical parts by laser triangulation
scanning**, with automated pass/fail quality-control reporting.

The question underneath it: can a compact optical system inspect large machined
cylinders to gauge-grade uncertainty — and *prove* that claim with a defensible
uncertainty statement, rather than assert it from a datasheet?

| | |
|---|---|
| Measurands | Outside diameter, inside diameter, roundness, wall thickness |
| Part class | Machined steel cylinders — bores from 127 mm, OD to 203 mm, length to 610 mm |
| Metrological bar | Expanded uncertainty **U(k=2) ≤ 25 µm** against a 254 µm part tolerance — **U/T ≤ 10%** (gauge-capable) |
| Validation | Full **GUM/NIST uncertainty budget** (Type A + Type B → u_c → U = k·u_c) plus **Gage R&R** measurement system analysis |
| Cost envelope | Engineered to a **~US$25,000** bill of materials |
| Output | Automated pass/fail QC report per part |

The point is not the scanner — it is the proof. A measurement device you cannot put an
uncertainty statement on is an opinion generator.

## How the measurement works — high level

The measurement approach is a five-stage pipeline. The *logic* of the pipeline is
public; the hardware that implements it is not (see the IP note below).

```mermaid
flowchart LR
    A[Scan] --> B[Condition] --> C[Fit] --> D[Quantify] --> E[Decide]
```

1. **Scan** — laser-triangulation profiles of the part surface, non-contact.
2. **Condition** — filter dropouts, outliers and reflection artefacts out of the raw
   profiles ([why machined steel fights back](foundations/laser-triangulation.md)).
3. **Fit** — least-squares geometry (circle, cylinder) turns thousands of noisy points
   into the measurands.
4. **Quantify** — a GUM/NIST uncertainty budget (Type A + Type B, with Monte Carlo
   cross-checks) attaches a U(k=2) to every reported number.
5. **Decide** — pass/fail against the tolerance *with the uncertainty accounted for*
   (ISO 14253-style decision rules), emitted as a QC report.

## What's in this repo

| Piece | What it gives you |
|---|---|
| [`docs/uncertainty-primer.md`](docs/uncertainty-primer.md) | A didactic GUM/NIST primer: Type A/B uncertainty, combined and expanded uncertainty, and why U/T ≤ 10% is the line between a gauge and a guess |
| [`foundations/laser-triangulation.md`](foundations/laser-triangulation.md) | Working notes on the sensing principle: Scheimpflug optics, the specs that matter, error sources on machined metal |
| [`foundations/measurement-uncertainty.md`](foundations/measurement-uncertainty.md) | Terse working notes on the GUM chain, gauge capability and Gage R&R |
| [`demos/circle_fit_monte_carlo.py`](demos/circle_fit_monte_carlo.py) | Runnable demo: least-squares circle fitting on synthetic laser profiles, with Monte Carlo propagation to an expanded uncertainty |

## Quickstart — watch uncertainty propagate

NumPy is the only dependency:

```bash
python demos/circle_fit_monte_carlo.py
```

Deterministic output (fixed seed, 2,000 Monte Carlo runs):

```text
true diameter          :   152.4000 mm
mean fitted diameter   :   152.4003 mm   (bias +0.26 um)
per-point sensor noise :        5.0 um (1 sigma)
fit std dev (Type A)   :       8.23 um
expanded U (k=2)       :      16.47 um   [fit noise only]
```

What it demonstrates: a least-squares fit averages 800 points at 5 µm noise each into
a diameter estimate with **U(k=2) = 16.47 µm of fit noise** — the statistical machinery
that makes micrometre-level optical metrology possible at all.

> **Honesty note.** This is a *method* validation on **synthetic data** — simulated
> Gaussian noise, not real sensor readings — and it covers **only the fit-noise row**
> of a real uncertainty budget. Calibration, linearity, thermal and fixturing rows
> stack on top. It is not an empirical result of the thesis system.

## Roadmap

- [x] Foundations notes — laser triangulation, measurement uncertainty
- [x] Monte Carlo circle-fit demo (synthetic, NumPy-only)
- [x] GUM/NIST uncertainty primer ([`docs/uncertainty-primer.md`](docs/uncertainty-primer.md))
- [ ] Roundness / form-error fitting demo (synthetic) — likely next
- [ ] Gage R&R worked example on a synthetic crossed study
- [ ] Empirical validation results and system photos — **after IP review and thesis submission (2026)**

This repo updates when material clears review, not on a schedule.

## Intellectual property note

System architecture, optical and mechanical design, CAD, sensor selection, suppliers,
and the project's actual uncertainty budget are **intentionally withheld pending
intellectual-property review**. What lands here is the shareable layer: the physics,
the statistics, and generic, runnable demonstrations of the methods. Please don't read
absence as omission — the line is deliberate.

## Related public work

- [QArm fruit sorting](https://github.com/PieroJF/Robot-qarm-fruit-sorting) —
  vision-guided pick-and-place, analytical IK, hand-eye calibration (Umeyama SVD).
  Team of 4 — my role: camera–arm calibration, fruit-detector tuning, voice
  control, GUI concurrency.
- [Autonomous navigation on inclined terrain](https://github.com/PieroJF/Autonomous-Navigation-and-3D-Mapping-for-Grass-Cutting-Robots-on-Inclined-Terrains) —
  OctoMap-style mapping, ICP, traversability analysis in C. Team of 4 — my role:
  LiDAR pipeline, occupancy grid + ICP, traversability cost function, co-developed
  the 6-state EKF.
- [FrED Factory assembly cell](https://github.com/PieroJF/Fred-Factory-xArm-robot-assembly-line) —
  xArm 6 + Siemens PLC + machine vision workcell. Team of 5 — my role: robot
  programming and integration.

## License

[MIT](LICENSE).

---

<sub>Curated and intentional. If it's here, it's meant to be shared.</sub>

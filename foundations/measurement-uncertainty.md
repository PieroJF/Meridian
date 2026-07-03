# Measurement Uncertainty — Working Notes

The GUM chain and gauge-capability logic, as used to decide whether a measurement
system is fit for a tolerance. Textbook material (JCGM 100, NIST TN 1297, AIAG MSA);
nothing project-specific.

## Why "resolution" is not the answer

A sensor that reads to 0.1 µm can still be a terrible gauge for a ±0.1 mm tolerance
if it drifts with temperature, disagrees between operators, or carries a calibration
offset. The question is never "how fine does it read" but **"how wide is the
interval within which the true value plausibly lies"** — that interval is the
expanded uncertainty U.

## The GUM chain

1. **Type A evaluation** — statistical. Repeat the measurement n times under
   defined conditions; the standard uncertainty of the mean is
   `u_A = s / √n` (s = sample standard deviation).

2. **Type B evaluation** — everything you can't get from repetition. Calibration
   certificate of the reference artefact, sensor linearity from the datasheet,
   resolution quantisation (`a/√12` for resolution a), thermal expansion
   (`ΔL = α·L·ΔT`), fixturing repeatability. Each source gets converted to a
   standard uncertainty assuming a distribution (rectangular → divide the half-width
   by √3, normal from a k=2 certificate → divide by 2).

3. **Combine** — root-sum-square of all independent contributions:
   `u_c = √(Σ u_i²)`. Correlated sources need covariance terms; the safe design
   move is to make sources independent by construction.

4. **Expand** — `U = k·u_c`, with k=2 giving ~95% coverage for a roughly normal
   combined distribution.

Report as: `D = 152.4000 mm ± 0.025 mm (k=2)`.

## The budget table

The working artefact is a table with one row per source — it tells you where to
spend engineering effort (attack the biggest row, ignore the rest):

| Source | Type | Distribution | u (µm) |
|---|---|---|---|
| Repeatability (25 reps) | A | normal | … |
| Reference artefact calibration | B | normal (k=2 cert) | … |
| Sensor linearity | B | rectangular | … |
| Resolution | B | rectangular | … |
| Thermal (part + frame) | B | rectangular | … |
| **Combined u_c** | | RSS | … |
| **Expanded U (k=2)** | | | … |

## Gauge capability

Convention: a measurement system is **capable** for tolerance T when
**U/T ≤ 10%** (some industries accept ≤ 20% for non-critical features). At
U/T = 10%, the gauge consumes a tenth of the tolerance band — measurement decisions
near the limits stay trustworthy.

## Gage R&R (MSA)

The GUM budget is bottom-up prediction; **Gage R&R is the top-down check** that
reality agrees. A crossed study (typically 10 parts × 3 operators × 3 trials)
decomposes observed variation into equipment variation (repeatability), appraiser
variation (reproducibility), and part-to-part variation. Acceptance per AIAG MSA:

| %GRR (of tolerance or study variation) | Verdict |
|---|---|
| < 10% | acceptable |
| 10–30% | conditional — depends on application and cost |
| > 30% | not acceptable |

A system that passes its GUM budget but fails GR&R has an unmodelled source —
usually fixturing, operator interaction, or drift between sessions. That gap is
information, not embarrassment.

## References

- JCGM 100:2008 — *Guide to the Expression of Uncertainty in Measurement* (the GUM)
- NIST Technical Note 1297 — *Guidelines for Evaluating and Expressing Uncertainty*
- AIAG — *Measurement Systems Analysis*, 4th ed.
- ISO 14253-1 — decision rules for proving conformance with specifications

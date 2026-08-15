# Measurement Uncertainty — A Practical Primer

*Type A, Type B, combined, expanded — and why U/T ≤ 10% is the line between a gauge
and a guess.*

This is a didactic walk through the GUM/NIST framework for expressing measurement
uncertainty, written for engineers who need to answer one question: **is this
measurement system good enough for this tolerance?** Everything here is textbook
material (JCGM 100 "the GUM", NIST TN 1297, AIAG MSA) — nothing project-specific.

Companions in this repo: the terse working-notes version lives in
[`foundations/measurement-uncertainty.md`](../foundations/measurement-uncertainty.md),
and [`demos/circle_fit_monte_carlo.py`](../demos/circle_fit_monte_carlo.py) is a
runnable illustration of the Type A / Monte Carlo half of the story.

---

## 1. A measurement is an interval, not a number

A sensor that *reads* to 0.1 µm is not a sensor that *measures* to 0.1 µm.
Resolution says how fine the display steps are; it says nothing about calibration
offsets, drift, operator effects, or the physics of the surface being measured.

The GUM's answer is to stop reporting bare numbers and report **intervals**:

```text
D = 152.4000 mm ± 0.025 mm   (k = 2)
```

Read: "the true diameter plausibly lies within ±25 µm of 152.4000 mm, with roughly
95% coverage." The half-width of that interval is the **expanded uncertainty U**.
Producing a defensible U is the entire game; the rest of this primer is the recipe.

A useful distinction to keep straight:

- **Error** = (measured value − true value). Unknowable in practice, because the true
  value is unknowable. A specific miss.
- **Uncertainty** = quantified doubt about the result. An interval you *can* evaluate,
  and the thing standards ask you to report.

## 2. Type A — what repetition tells you

A **Type A** evaluation is any uncertainty estimated *statistically from repeated
measurements*. Measure the same feature n times under defined conditions, compute the
sample standard deviation `s`, and:

- uncertainty of a **single** measurement: `u = s`
- uncertainty of the **mean** of n measurements: `u_A = s / √n`

That √n is why averaging is the cheapest accuracy upgrade in metrology — and why
uncertainty statements must say *what* they apply to (one shot or a mean of 25).

Two subtleties worth internalizing:

1. **Conditions define what you captured.** Back-to-back repeats capture short-term
   noise (repeatability). Re-fixture the part, change operator, come back tomorrow —
   the scatter grows, because you are now sampling more of reality
   (reproducibility). A Type A number is only as honest as its conditions.
2. **Repetition cannot see constant offsets.** If the instrument reads 10 µm high
   every single time, `s` is blind to it. That is what Type B is for.

The Monte Carlo demo in this repo is a pure Type A machine: it "measures" a synthetic
cylinder 2,000 times and lets the scatter of the fitted diameters *be* the statistic.

## 3. Type B — what repetition can't tell you

A **Type B** evaluation is any uncertainty estimated *by other means*: certificates,
datasheets, physics, experience. Typical sources for a dimensional system:

| Source | Where the number comes from |
|---|---|
| Reference artefact calibration | The artefact's calibration certificate |
| Instrument linearity | Manufacturer datasheet |
| Resolution / quantisation | The instrument's least significant step |
| Thermal expansion | Materials physics: `ΔL = α·L·ΔT` |
| Fixturing / re-mounting | Dedicated experiments or experience |

Each source arrives as a bound or a stated interval, and must be converted to a
**standard uncertainty** (a 1-sigma equivalent) by assuming a distribution:

| You are given | Assume | Divide by |
|---|---|---|
| A certificate quoting ±X at k=2 | Normal | 2 |
| A datasheet limit "±a" with no other info | Rectangular (uniform) | √3 |
| A resolution step of a | Rectangular over one step | √12 |
| "Somewhere near the middle" bounds | Triangular | √6 |

The rectangular/√3 rule is the workhorse: when a manufacturer says "±a" and nothing
else, honesty requires assuming the value could be anywhere in that band.

**Thermal deserves special respect at micrometre targets.** Steel grows by roughly
11.5 µm per metre per °C. A 610 mm steel part therefore changes ~7 µm per °C — on
the same order as an entire gauge-capable uncertainty budget. Temperature is not a
footnote; it is a first-class budget row.

## 4. Combine — the root-sum-square

With every source expressed as a standard uncertainty `u_i`, and provided the sources
are independent, they combine as a root-sum-square into the **combined standard
uncertainty**:

```text
u_c = √(u_1² + u_2² + ... + u_n²)
```

Two practical consequences:

- **The biggest row dominates.** Because contributions add in quadrature, a 10 µm row
  next to a 3 µm row means the 3 µm row is almost irrelevant. Engineering effort goes
  to the largest row; polishing small rows is procrastination with extra steps.
- **Independence is an assumption you must earn.** Correlated sources need covariance
  terms (GUM §5.2), which are painful. The better design move is to make sources
  independent *by construction* — separate the calibration path from the measurement
  path, control temperature rather than model correlated drifts.

When the measurement function is significantly non-linear, the analytic RSS can
mislead — the GUM's Supplement 1 (JCGM 101) answer is **Monte Carlo propagation**:
simulate the inputs, push them through the actual computation, and read the output
distribution directly. That is exactly what the demo script does for a circle fit.

## 5. Expand — U = k·u_c

The combined `u_c` is a 1-sigma quantity: an interval of ±u_c covers only ~68% of a
normal distribution. Industry wants more confidence than that, so the GUM defines the
**expanded uncertainty**:

```text
U = k · u_c        (k = 2  →  ~95% coverage)
```

k = 2 is the near-universal industrial default. State it explicitly every time —
"±25 µm" without a coverage factor is ambiguous by a factor of two.

## 6. The budget table — the working artefact

The deliverable of all of the above is one table, with one row per source:

| Source | Type | Distribution | u (µm) |
|---|---|---|---|
| Repeatability (mean of n) | A | normal | … |
| Reference artefact calibration | B | normal (k=2 cert) | … |
| Sensor linearity | B | rectangular | … |
| Resolution | B | rectangular | … |
| Thermal (part + structure) | B | rectangular | … |
| Fixturing | B | evaluated | … |
| **Combined u_c** | | RSS | … |
| **Expanded U (k=2)** | | | … |

This table is not paperwork — it is a *design tool*. It tells you where the next
engineering hour goes (the biggest row) and it is the evidence you present when
someone asks "why should I believe this machine?"

## 7. Why U/T ≤ 10% matters in QC

Now the payoff. Suppose a part feature carries a tolerance band of total width **T**,
and your measurement system has expanded uncertainty **U**. Every measurement near a
tolerance limit is a bet, and U is the size of your blind spot.

ISO 14253-1 formalizes it with **guard bands**: to *prove* a part conforms, you must
shrink the acceptance zone by U at each end. The band you can actually pass parts in
is `T − 2U` wide:

- At **U/T = 10%**, guard-banding costs you 20% of the tolerance band. Livable.
- At **U/T = 30%**, you surrender 60% of the band — you now reject large numbers of
  genuinely good parts, or you skip guard-banding and ship bad ones.
- At **U/T = 50%**, measurement near the limits is a coin flip dressed as data.

Hence the convention: a measurement system is **gauge-capable** for a tolerance when
**U/T ≤ 10%** (some industries accept ≤ 20% for non-critical features). The gauge is
allowed to consume at most a tenth of the tolerance it polices.

Concrete pairing, taken from this repo's thesis context: a part tolerance of
T = 254 µm and a system target of U(k=2) ≤ 25 µm gives U/T ≈ 9.8% — just under the
gauge-capability line. That is not a coincidence; the target was *derived* from the
tolerance, which is the correct direction of travel: tolerance first, then the
uncertainty budget the tolerance can afford, then the instrument that budget permits.

## 8. The top-down check — Gage R&R

A GUM budget is a **bottom-up prediction** built from certificates and datasheets.
**Gage R&R** (from AIAG's Measurement Systems Analysis) is the **top-down check**
that reality agrees. A crossed study — typically 10 parts × 3 operators × 3 trials —
decomposes the observed variation into:

- **Repeatability** (equipment variation): same operator, same part, re-measured.
- **Reproducibility** (appraiser variation): different operators on the same parts.
- **Part-to-part**: the variation you actually want to see.

Acceptance per AIAG, on %GRR (measurement variation as a share of tolerance or study
variation): **< 10%** acceptable · **10–30%** conditional · **> 30%** not acceptable.

The two views discipline each other. A system that passes its GUM budget but fails
Gage R&R has an unmodelled source — usually fixturing, operator interaction, or drift
between sessions. That gap is information, not embarrassment: it points at the
missing budget row.

## 9. Worked thread — the demo, end to end

[`demos/circle_fit_monte_carlo.py`](../demos/circle_fit_monte_carlo.py) runs the
Type A / Monte Carlo half of this primer on synthetic data: a 60° arc of a 152.4 mm
cylinder, sampled at 800 points per profile with 5 µm (1σ) per-point noise, fitted by
least squares, 2,000 times. With its fixed seed it reproduces exactly:

```text
fit std dev (Type A)   :       8.23 um
expanded U (k=2)       :      16.47 um   [fit noise only]
```

Two lessons, one per direction:

1. **Averaging works.** Individual points are noisy at 5 µm; the fitted diameter's
   own scatter (8.23 µm across full fits of 800-point arcs, U(k=2) = 16.47 µm) shows
   how a least-squares fit concentrates hundreds of weak observations into one strong
   one. This is the statistical engine of optical metrology.
2. **One row is not a budget.** 16.47 µm of fit noise against a 25 µm total target
   does *not* mean the target is met — it means the fit-noise row leaves room for the
   calibration, linearity, thermal and fixturing rows that RSS on top of it. And this
   is synthetic data: a method validation, not an empirical result.

## 10. Common mistakes

- **Quoting resolution as accuracy.** The display step is the *smallest* row of the
  budget, never the whole budget.
- **Reporting 1σ as if it were coverage.** Always state U with its k factor.
- **RSS-ing correlated sources.** Thermal effects on part and frame, for example, may
  move together; RSS of dependent terms understates u_c.
- **Ignoring temperature.** At micrometre targets on decimetre steel parts, °C-level
  drifts are budget-dominating (§3).
- **Treating Gage R&R as a substitute for calibration.** GR&R sees scatter, not bias.
  A perfectly repeatable, perfectly reproducible gauge can still read 50 µm high all
  day. Only comparison to a calibrated reference catches that.
- **Padding the budget "to be safe".** An inflated U fails good parts at the guard
  bands. Honesty cuts both ways.

## References

- JCGM 100:2008 — *Guide to the Expression of Uncertainty in Measurement* (the GUM)
- JCGM 101:2008 — *Supplement 1: Propagation of distributions using a Monte Carlo method*
- NIST Technical Note 1297 — *Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results*
- AIAG — *Measurement Systems Analysis*, 4th ed.
- ISO 14253-1 — *Decision rules for verifying conformity or nonconformity with specifications*

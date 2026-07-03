"""Circle fitting on synthetic laser-line profiles + Monte Carlo uncertainty.

Simulates what a laser line profiler sees looking at a cylinder cross-section
(a circular arc corrupted by sensor noise), fits a circle by least squares,
and propagates the noise to a diameter uncertainty via Monte Carlo.

Generic textbook methods only:
  - Kasa algebraic circle fit (linear least squares) as the seed
  - Gauss-Newton refinement of the geometric (orthogonal) fit
  - Monte Carlo repetition -> standard deviation -> expanded uncertainty U(k=2)

Requires NumPy only:  python circle_fit_monte_carlo.py
"""

from __future__ import annotations

import numpy as np

# ---------------------------------------------------------------- synthetic data

TRUE_RADIUS_MM = 76.2          # 152.4 mm (6 in) diameter cylinder
ARC_DEGREES = 60.0             # a line profiler sees a limited arc, not the full circle
POINTS_PER_PROFILE = 800       # typical line-profiler X resolution
NOISE_SIGMA_MM = 0.005         # 5 um 1-sigma per-point sensor noise
N_MONTE_CARLO = 2000
RNG = np.random.default_rng(20260703)


def synthetic_profile(rng: np.random.Generator) -> np.ndarray:
    """One noisy arc profile, shape (n, 2), centred roughly like a real scan."""
    half = np.deg2rad(ARC_DEGREES) / 2.0
    theta = np.linspace(-half, half, POINTS_PER_PROFILE)
    x = TRUE_RADIUS_MM * np.sin(theta)
    z = TRUE_RADIUS_MM * np.cos(theta)
    noise = rng.normal(0.0, NOISE_SIGMA_MM, size=(POINTS_PER_PROFILE, 2))
    return np.column_stack([x, z]) + noise


# ------------------------------------------------------------------- circle fits

def fit_circle_kasa(pts: np.ndarray) -> tuple[float, float, float]:
    """Algebraic (Kasa) fit: linear LSQ on x^2+y^2 + D x + E y + F = 0."""
    x, y = pts[:, 0], pts[:, 1]
    a = np.column_stack([x, y, np.ones_like(x)])
    b = -(x**2 + y**2)
    (d, e, f), *_ = np.linalg.lstsq(a, b, rcond=None)
    cx, cy = -d / 2.0, -e / 2.0
    r = float(np.sqrt(cx**2 + cy**2 - f))
    return float(cx), float(cy), r


def fit_circle_geometric(pts: np.ndarray, iterations: int = 20) -> tuple[float, float, float]:
    """Gauss-Newton refinement of the geometric fit, seeded by Kasa."""
    cx, cy, r = fit_circle_kasa(pts)
    for _ in range(iterations):
        dx = pts[:, 0] - cx
        dy = pts[:, 1] - cy
        dist = np.hypot(dx, dy)
        residual = dist - r
        # Jacobian of residual w.r.t. (cx, cy, r)
        jac = np.column_stack([-dx / dist, -dy / dist, -np.ones_like(dist)])
        step, *_ = np.linalg.lstsq(jac, -residual, rcond=None)
        cx, cy, r = cx + step[0], cy + step[1], r + step[2]
        if np.linalg.norm(step) < 1e-12:
            break
    return float(cx), float(cy), float(r)


# ------------------------------------------------------------------- monte carlo

def main() -> None:
    diameters = np.empty(N_MONTE_CARLO)
    for i in range(N_MONTE_CARLO):
        pts = synthetic_profile(RNG)
        _, _, r = fit_circle_geometric(pts)
        diameters[i] = 2.0 * r

    mean_d = diameters.mean()
    u_fit = diameters.std(ddof=1)          # standard uncertainty of ONE profile's fit
    expanded = 2.0 * u_fit                  # U(k=2), fit-noise contribution only

    true_d = 2.0 * TRUE_RADIUS_MM
    print(f"true diameter          : {true_d:10.4f} mm")
    print(f"mean fitted diameter   : {mean_d:10.4f} mm   (bias {1e3 * (mean_d - true_d):+.2f} um)")
    print(f"per-point sensor noise : {1e3 * NOISE_SIGMA_MM:10.1f} um (1 sigma)")
    print(f"fit std dev (Type A)   : {1e3 * u_fit:10.2f} um")
    print(f"expanded U (k=2)       : {1e3 * expanded:10.2f} um   [fit noise only]")
    print()
    print("Note how the fit averages hundreds of noisy points into a diameter")
    print("far more precise than any single point -- and note this is ONLY the")
    print("fit-noise row of a real uncertainty budget. Calibration, linearity,")
    print("thermal and fixturing rows still stack on top (see foundations/).")


if __name__ == "__main__":
    main()

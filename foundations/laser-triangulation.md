# Laser Triangulation — Working Notes

Textbook-level notes on the sensing principle behind laser line profilers and
single-point triangulation sensors. Nothing here is project-specific.

## Operating principle

A laser projects a spot (point sensor) or a stripe (line profiler) onto the target.
A camera observes the illuminated region from a known baseline angle. As the surface
moves toward or away from the sensor, the image of the spot/stripe shifts across the
detector; with the baseline geometry calibrated, that shift maps to distance.

Line profilers image the whole stripe at once, returning a 2D profile (hundreds to
thousands of points per exposure) in the sensor's X–Z plane. Point sensors return a
single distance but can be packaged far smaller and often reach better single-point
linearity for a given budget.

The camera is usually tilted per the **Scheimpflug condition** so the entire
measuring range stays in focus: image plane, lens plane, and the laser plane
intersect in a common line.

## Specifications that matter when selecting a sensor

| Spec | What it means | Why it bites |
|---|---|---|
| Stand-off (SMR) | Distance from sensor face to the start/middle of the range | Sets packaging: how close the body has to fly over the surface |
| Measuring range (MR) | Usable depth window | Bigger range generally trades away resolution and linearity |
| Linearity | Systematic deviation across the range, usually ±% of MR | This is the floor of your Type B budget — resolution numbers on the datasheet are not accuracy |
| Resolution | Smallest detectable change (often quoted at an averaging setting) | Marketing favourite; check the averaging/exposure behind it |
| Profile width (line sensors) | Stripe length at stand-off | Determines coverage per exposure and lateral point density |
| Laser class | Typically 2/2M/3R for metrology heads | Drives the safety case (enclosure, interlocks, training) |

Rule of thumb from the datasheet fine print: **specified linearity assumes a
cooperative surface**. Machined steel is not one.

## Error sources on machined metal

- **Specular reflection.** Ground/turned steel behaves partly like a mirror. At the
  wrong incidence angle the return either saturates the detector or misses it
  entirely (dropout). Managing incidence geometry is half the job.
- **Speckle.** Coherent illumination on a rough surface produces interference
  speckle, which shifts the imaged centroid randomly — a fundamental noise floor
  proportional to surface roughness and optics geometry.
- **Penumbra / occlusion.** On concave geometry (bores, grooves) either the laser or
  the camera line of sight gets clipped. Triangulation needs both paths clear.
- **Secondary reflections.** Shiny concave surfaces can bounce the stripe onto the
  detector from a second path, producing ghost profiles that must be filtered.
- **Surface colour/finish transitions.** Absorptivity changes shift the effective
  centroid (spot deformation error).
- **Thermal drift.** Both the sensor optics and the part expand; a 610 mm steel part
  grows ~7 µm per °C per 610 mm (α ≈ 11.5 µm/m·°C). At micrometre targets,
  temperature is a first-class citizen of the uncertainty budget.

## Point vs line, in one paragraph

A line profiler buys you form information per exposure (roundness, local defects,
edges) and faster area coverage; a point sensor buys you packaging freedom and, at
fixed cost, often better per-point linearity. Which one wins depends on the
measurand and the space you have to put the sensor in — not on either being
"better".

## References

Standard starting points: JCGM 100 (GUM) for uncertainty; ISO 25178 / surface
texture literature for speckle behaviour; sensor vendor application notes
(Micro-Epsilon, Keyence, LMI, RIFTEK) for triangulation geometry and Scheimpflug
optics.

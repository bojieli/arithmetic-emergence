# Can an already moving pulse accept a new binary label?

**A locally written label was readable and concentrated near the moving carrier at the three late checks in all nine expanded tests.** At an earlier check the same label occupied less than half of the global internal contrast in every case. This establishes late capture under controlled writing. It leaves open how reliably the label can be recovered at intermediate times.

This experiment follows the late multiplication tests in ../../round55/aperture. Those measurements found a readable product even without a carrier, in a weak tail of a distributed response. Here an external device writes a spatial profile taken from a reference simulation. Multiplication plays no role in constructing this bit.

## Writing and reading

Use the arithmetic real wave model from ../../round52/mobile. Its periodic base has three axes X, Y and W, microscopic spacing 0.2 and five internal residues. A Y step adds the integer x coordinate to the residue. Single-site neighbor differences have weight 0.25 and five-site differences have weight one. The local acceleration additionally contains −u + 0.1u log(max(u²,10⁻¹⁰⁰)). The time step is 0.2.

Start two independent carriers with speed parameter 0.35. The first is uniform across residues. A positive pilot also has a weak 0.004 first harmonic. After 60 time units, extract the pilot's complex first harmonic at each site for the current and previous slices. Inside a sphere of radius R add half of this harmonic to the neutral carrier with either a positive or negative sign. A second set of trials writes the same two slices to an otherwise empty lattice. The changes to the current field and backward difference are identical between the two backgrounds. Nothing further is written.

Compare opposite signs by subtracting the fields and centered velocities, then separating their residue means and deviations. Internal contrast sums the squared deviations. Neutral contrast sums the squared means over the five residues. The centered velocities use the subsequent evolution, so the initial measured contrast can differ slightly between the two backgrounds even with identical written slices. These are variable quadratic diagnostics. No conservation of the information-bearing component is assumed.

A separate reader receives one trial's first harmonic D in the moving central cell and a time-dependent phase reference P from the continued pilot, adjusted for the programmed rotation. It guesses the sign of the real part of D/P. The score is twice that quantity times the true sign. Both signs must exceed 0.25 with pilot amplitude at least 0.0004. The reference phase, writer, tracker and exact time of measurement are external resources.

## Why the first set failed

On the 300 × 120 × 300 grid the decision times were +36, +48 and +60 after the write. Each case required concentration and readable signs at all three times.

* With R=2 the lowest moving fraction across the three observations ranged from 27.6% to 29.7% across directions. The sign margin also failed.
* At R=4 the signs passed, but by +60 moving fractions fell to 44.1%–45.8%, below the required 50%. Using the same perturbation on both time slices also failed.
* At R=8 at least 81.2% remained in the moving ball. The corresponding blank fractions at +36 were 54.8%–55.9%. No fraction could exceed twice the blank then. This mathematical obstruction occurred in three of nine R=8 observations, three of 36 primary decision observations and three of 63 across both stages. The frozen failures remain. At +48 and +60 the same R=8 inputs passed the spatial, matched-sign and additional absolute contrast tests.

The initial radius changes the amount written as well as the spatial shape. No cross-radius comparison here isolates those effects. Within a matched radius and direction the carrier and blank receive the same perturbation.

## Longer, larger tests

Use R=4 in the 500 × 150 × 500 grid. For each of the three directions test the original profile, a phase rotation of π/3 and that rotation combined with a one-unit transverse displacement. At +96, +108 and +120 all nine cases passed both the original criteria and an additional check requiring absolute local contrast more than twice the matched blank. Each moving center was at least 31.83 physical units from the initial write center. The detector radius was five. Neither the original write support nor the stationary and reflected radius-five detectors overlapped the moving ball.

Across those 27 measurements the moving ball contained 58.64% to 78.21% of the instantaneous internal contrast. The moving blank fraction was 0.38% to 2.85%, and the stationary and reflected fractions in the carrier runs stayed below 0.32%. Absolute local internal contrast was 35.1 to 270.4 times the matched blank. The largest neutral contribution to the full sign contrast was 0.108%. The smallest signed projection was 0.3755. The mobile label remained detectable at these times even for the shifted input.

For a concrete matched comparison, the W launch at zero rotation started with whole-grid internal contrast 0.46366 on the carrier and 0.47303 on blank. The following values use the same radius-five ball at the same times.

| Time since writing | Carrier local | Blank local | Carrier local / initial | Blank local / initial | Absolute ratio |
|---:|---:|---:|---:|---:|---:|
| 96 | .55587 | .01049 | 1.199 | .0222 | 53.0 |
| 108 | .49039 | .00540 | 1.058 | .0114 | 90.8 |
| 120 | .50171 | .00266 | 1.082 | .0056 | 188.8 |

The diagnostic can exceed its initial amount because of nonlinear coupling and differing velocity contributions. Across the expanded decision times, 1.018–1.199 initial units were present locally in the carrier runs. The blank retained 0.0042–0.0325, a loss of 96.75%–99.58% relative to its own initial value.

At +60 even these larger-grid trials had moving shares of just 44.4%–46.6%. Among their eight sampled times beyond support and detector separation, each passed seven. The matched original-phase comparison over the two domains through +60 changed the moving share by at most 0.0041 in the carrier runs. The later success reflects a change across time. The sparse readings alone do not demonstrate uninterrupted storage. See ../window for intermediate radii and ../../round57/contiguous for denser R=4 observations.

## Reproduction

The prospective settings and frozen criteria are in protocol.md and protocol.sha256. The analysis files are results.json, matched.json and matched.md. The second analysis adds separation from the original write support and absolute twofold contrast checks. Its per-time records include moving, fixed, mirror, blank, normalized and unnormalized measurements.

    shasum -a 256 -c protocol.sha256
    python3 run.py
    python3 compare.py

For fresh GPU histories first run python3 launch.py on the authorized cloudml GPU 0 with CUDA 13.1. Each raw row gives direction index (W, X, diagonal), expanded flag, case, blank flag, radius, Y shift in sites, zero backward increment flag, phase rotation, elapsed time, physical X and W centers, complex pilot, plus and minus first harmonics as real and imaginary parts, then pairs of internal and neutral squared contrast for whole domain, moving, fixed and reflected balls. Parallel floating-point reductions can change final digits upon recomputation.

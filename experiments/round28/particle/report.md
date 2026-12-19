# Can the generated fifth harmonic travel without its sources?

**Yes, with external filtering in this model.** At t = 44 the desired mode carried only a small fraction of the field intensity. A Fourier projection removed every other internal harmonic. The remaining field traveled for 180 further time units without any additional intervention. This experiment tests autonomous propagation after selection. It leaves spontaneous separation and the construction of a physical filter unresolved.

## What was done

Run `python3 run.py` with Python 3 and a C++17 compiler. The axial coordinate has spacing h = 1/n and the periodic internal coordinate has 12n² sites at spacing h². Each positive axial step also advances the internal index by n/2. The reduced equation, with two transverse Gaussians fixed by separation, is

    u_tt = Δ_diag u + 0.75 Δ_internal u − (1.2 − 0.1 log |u|²)u.

At zero time the superposition uses characters exp[2πir(s − j n/2)/(12n²)] at internal index s and centered axial index j. The launch labels (0, 1, 4) have respective amplitudes (1, 0.3, 0.3) and velocities (0, 0.2, −0.75). We use the initial value and derivative of

    a exp(−0.05 γ² (x + 16v − vt)² + iγω(t − v(x + 16v))),
    γ = (1 − v²)^(−1/2),    Cᵣ = 0.75 [2n² sin(πr/(12n²))]²,
    ω² = 1.3 + Cᵣ − 0.2 log a.

All internal modes evolve together until extraction. At that instant we retain the fifth Fourier coefficient f and the fifth coefficient of the centered time derivative. There is no amplitude rescaling or replacement by a fitted pulse. The projected field has uniform modulus around the internal circle at any given axial position. Thus its subsequent single-character evolution is an exact restriction of the discrete spatial equation, with Δ_diag becoming the ordinary axial difference and the internal term becoming −C₅ f. This restriction precludes perturbations in other characters.

The independently evolved pure Gaussian has the same starting intensity centroid, integrated intensity P = h Σ |f|² and carrier K = arg Σ conj(fⱼ₊₁) fⱼ / h, where division by h follows the argument. Its γ and amplitude satisfy K = γωv and P = a²√(π/0.1)/γ. The analytic derivative fixes its launch velocity field. We do not match energy or charge. Absolute normalized complex overlap compares the two solutions directly, removing an overall phase and scale while retaining position differences. A separate shape score compares each pulse with the initial Gaussian translated to its own current centroid.

The leapfrog time step is h² divided by the subdivision parameter. Each stage starts with a second-order Taylor step. Log arguments are bounded below by 10⁻¹⁰⁰. Initial endpoints are fixed at ±60, with a check at ±80. After filtering we extend with zeros to ±260. No reflected wave from those new endpoints can return to the core at continuum signal speed during the run. JSON configuration entries give n, subdivision, initial half-length and extraction time. Traces sample each unit of time after filtering. Power denotes integrated squared amplitude, which can vary independently of energy and charge.

## Results

At h = 1/6 the filter retained 0.03582% of the initial-at-filter intensity. Over the next 180 units the centroid traveled 113.204 units at average velocity −0.62891, close to the matched Gaussian's measured −0.63015. The two centroids finished 0.224 units apart. The control's nominal continuum velocity was −0.64453.

At elapsed times 0, 60, 120 and 180 the two solutions' overlaps were 0.953, 0.906, 0.906 and 0.918. At every recorded time at least 90.99% of the isolated intensity lay within five units of its centroid and at least 96.57% of starting power remained. **The tails still spread.** RMS width grew from 2.52 to 6.81, while the control started at 1.71 and finished at 1.71. This supports persistence of a moving core over a finite interval. It does not establish an exact soliton or asymptotic stability.

## Checks

At h = 1/2, 1/4 and 1/6, distances were 89.92, 110.01 and 113.20. The two finer grids agree on motion within 3%, with minimum control overlaps 0.933 and 0.904. The coarse grid is unreliable. Halving the step in time at h = 1/4 changed the distance by 0.033, and increasing the initial box changed it by less than 10⁻⁸. On the finest grid the maximum relative post-filter energy and charge drifts of the extracted field were below 2.6 × 10⁻⁶ and 3 × 10⁻¹⁴. These checks apply after the nonconservative selection.

Delaying selection to t = 72 at h = 1/4 yielded distance 114.10, minimum control overlap 0.840 and minimum compactness 83.5%. The timing of extraction affects the quality of the traveling core.

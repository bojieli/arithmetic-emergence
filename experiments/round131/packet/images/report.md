# Periodic images explain the apparent return of the transverse core

At 7,232 ticks on 500²×1000, the original moving cylinder contains only .000141 of the launched signed action for the lower W packet. **95.46% of the current intensity lies in the diagonally opposite transverse quadrant.** This position is predicted from finite-box dispersion. A smaller box shows both the displacement and a strong return within the tested interval.

![Scaled displacement and return](images.svg)

## Calculation without fitting the image time

Let z be the upper root of the transverse Harper polynomial z⁵−10z³+(15−10 cos(2π/5))z−2 cos(5kₓ)−2 cos(5kᵧ) at kₓ=kᵧ=0. Write P′ for its z derivative. Differentiating twice gives z″=−50/P′. For the lower W branch the transverse Laplacian curvature is 50+50K/P′ and the group frequency curvature H=(∂ω/∂λ)(50+50K/P′)=27.63408. Use lattice phase in radians and physical time steps δ=.2. The branch has zero linear transverse slope. Keeping only the quadratic transverse change gives for mode index ℓ along either direction

    exp[−i nδ H (2πℓ/m)²/2] = exp[−iπ(n/N)ℓ²],
    N=m²/(2πδ H).

At n=N the phase equals (−1)^ℓ. This is a shift by half the transverse period. At N/2 it equals one on even ℓ and −i on odd ℓ. The coefficients of the identity and half-period translation are then (1−i)/2 and (1+i)/2. Two independent coordinates give four coherent copies. At 2N the quadratic multiplier returns to one. This approximation neglects higher derivatives, changing branch weights and axial bandwidth. It gives no guarantee of exact intensity replication or axial refocusing.

## Tests

After detecting a rebound in the first 500² trajectory we [specified](protocol.md) two finite-volume trials, including a new 400²×800 box. We integrated intensity over the entire axial dimension. Each site contributes to the nearest of four transverse locations displaced by zero or half a period in each coordinate. Ties split equally. The same CUDA evolution was repeated with additional diagnostics only. Positive γ=.001 results are below. All observations use the nearest multiple of eight updates to the analytically chosen times.

| m | N/2 tick | Four fractions at N/2 | N tick | Opposite at N | 2N tick | Original at 2N |
|---:|---:|---|---:|---:|---:|---:|
| 320 | 1472 | .249, .249, .249, .253 | 2952 | .9370 | 5896 | .8583 |
| 400 | 2304 | .247, .250, .250, .253 | 4608 | .9597 | 9216 | .8522 |

The strongest displacement, measured by the most negative mean of the first two directional cosine moments in the specified window, occurred at ticks 2,976 and 4,648. Their ratio 1.56183 is .043% below the predicted squared length ratio 1.5625. The uncoupled runs gave the same two trough times. Across all specified samples and quadrants the largest active versus free difference was 1.20×10⁻⁶. At 320² the diagnostic rerun agreed exactly on the original shared observations.

At 320² the signed core ratio was .00085 near N but .7960 near 2N. At 400² the corresponding ratios were .00020 and .6366. A single observation near the first return could suggest retention, even after almost complete displacement. For the [additional 500² test](mainbox.md), all shared quantities reproduced exactly. At tick 7,232 the original quadrant held .273% of intensity, each side quadrant about 2.13% and the opposite quadrant 95.46%. The observation confirms the mechanism at this endpoint. That run did not reach its predicted return time.

## Replay

Run `python3 run.py` and `python3 figure.py`. GPU regeneration uses `python3 image.py` then `python3 mainbox.py` with the [parent study's device requirements](../replay.md) and files. [Build note](fix.md). The eight extra D row fields inserted before the final two maxima are the first two transverse cosine moments for each axis and four quadrant intensity sums. The [arithmetic follow-up](../echo/report.md) uses the same quadratic phase law for modular translations.

# A screened source changes a moving clock even where it exerts no force

A packet moving toward a compact source gained momentum toward the source while lagging slightly behind its vacuum trajectory. In the reference box, removing only the spatially uniform potential eliminated 92% of the clock phase shift and more than 98% of the lag. It left momentum transfer unchanged. A delay is therefore insufficient evidence of the direction of a force.

These are first derivatives in source strength for infinitesimal charged probes. The calculation prescribes a static neutral field and solves the projected three-dimensional wave response. It does not evolve a source and a probe together.

## What the regulator can change

The quadratic term added in [round 122](../../round122/infrared/report.md) acts on the filtered counter mean S. A vacuum charged perturbation has zero mean. Its free dispersion is therefore exactly the earlier one. The new measurement is scattering by the **spatially varying screened response** of a localized source, including the uniform component that enters the absolute phase.

Use 25 residues, unit and fifth hopping weights $K=0.20890894205034952ε^2$ and $J=1+0.20890894205034952-K$, $D=K+25J$, $C=12(K+J)$, and spatial and temporal step $h=0.2ε$. The box has N sites per side and length L = Nh. The regulator is $μ=b\sqrt D/N$. We compare b = 1 with the image-offset choice b = 1.94576685434. An external source couples to S and follows the normalized four-tick ground profile. Its spatial shape is the convolution of two normalized five-site cubes. Define

$$
λ_q=4\sum_j[K\sin^2(q_j/2)+J\sin^2(5q_j/2)],\quad t_q=1-λ_q/C,
\quad F_q=\prod_j[(1+2\cos q_j+2\cos(2q_j))/5]^2 .
$$

The reduced filtered mean per unit source strength has spatial Fourier coefficients

$$
Φ_q=\frac{t_q^2 F_q}{ε N^3(λ_q+μ^2 t_q^2)} .
$$

The probe supplies its own spatial averaging. There is no second source-shaped filter. The factor $1/ε$ comes from differentiating the [bounded edge interaction](../../round118/packet/report.md) at zero field. The zero mode is $1/(εN^3μ^2)$. The source history is maintained from launch and has no turn-on ramp.

## Wave measurement

Use the exact magnetic cell and positive-frequency temporal states of [round 122's moving packets](../../round122/moving/report.md). The spectral amplitudes are Gaussian with spatial width parameter L/8, truncated to eleven Fourier bins in each direction. The center starts at W = 0.35L, incoming along negative W at nominal group velocity −0.68c. Track through T = L/5. The three-dimensional field is localized in both transverse directions. No uniform transverse average replaces the source.

The observable is the response of the packet projected onto its original positive-frequency band. The source can excite other bands, which this detector excludes. For incoming mode l and outgoing mode k, form the edge matrix element for each transferred Fourier wavevector q,

    Φ_q (λ_k + λ_l − λ_q) × cell overlap.

Here the first two eigenvalues are charged, the last neutral. The last term comes from the varying diagonal of the edge operator. Sum over all allowed transverse reciprocal-cell shifts, including the cell phase in the overlap. This retains the contribution of the compact source's fine structure.

Normalize modal action by $Q_k=\mathrm{Im}(\bar f_{k,0} f_{k,-1})$, with initial displacement $f_{k,0}=1$. For the above matrix element V the first variation of an action-normalized coefficient has the factor

$$
\frac{i\,0.04γ V_{kl}}{2\sqrt{Q_kQ_l}}
\sum_{n=0}^{t/h-1} G_n\bar f_{k,n}f_{l,n},\qquad γ=0.001 .
$$

This follows by taking the change in the discrete Wronskian against an unforced mode. The code evaluates each sum by its four-tick transfer and a geometric series. It includes adjacent unoccupied output bins to measure the centroid. This procedure gives the projected first variation directly, without subtracting two almost equal nonlinear simulations.

The clock reads minus the angle of the overlap with the vacuum packet. Momentum uses the action-weighted W wavenumber on this low band. The center is the angle of the first circular action moment divided by $2π/L$, computed from neighboring axial Fourier bins. Report the shifts relative to vacuum.

## Prediction and observations

Write the local frequency as $ω(p)+γH(p)Φ$. Compute H from the uniform mode transfer and use its momentum derivative and the vacuum curvature. For the path $W(t)=0.35L+vt$, convolve the screened mean with a Gaussian of the initial intensity width. For this averaged Φ the predicted first-order shifts are

$$
δθ=γ H\int Φ\,dt,\qquad δp=-γ H\int \partial_WΦ\,dt,
$$
$$
δW=γ H'\int Φ\,dt-γω''H\int (T-t)\partial_WΦ\,dt.
$$

The last expression contains both the explicit change in group velocity and the velocity change due to acquired momentum. The phase comparator is a vacuum overlap, so it uses the local frequency derivative without adding an endpoint translation phase.

Terminal wave shifts per unit source strength are shown below for b = 1. Phase is in microradians, momentum in units of $10^{-9}$ and displacement in units of $10^{-6}$ of the reported length unit.

| ε | N | Harmonic | Phase | Momentum | Displacement |
|---|---:|---:|---:|---:|---:|
| 1/8 | 6400 | 1 | −1.7973 | −9.724 | +1.0038 |
| 1/8 | 6400 | 5 | −0.9165 | −4.922 | +0.9967 |
| 1/8 | 12800 | 1 | −1.7960 | −4.869 | +1.0055 |
| 1/8 | 12800 | 5 | −0.9138 | −2.473 | +1.0033 |
| 1/16 | 12800 | 1 | −1.7940 | −9.713 | +1.0022 |
| 1/16 | 12800 | 5 | −0.9146 | −4.916 | +0.9956 |

Harmonic 5 has a smaller rest frequency and a smaller impulse, yet nearly the same positional lag. Doubling L also doubles the travel time, the initial distance and packet width. The near-invariance of phase and lag in those rows is specific to that scaling.

Across the twelve principal trials and all four observation times, the largest absolute relative deviations from the integrated predictions were 0.47% for phase, 0.67% for momentum and 2.88% for displacement. At ε = 1/8 and N = 6400, switching to b = 1.94576685434 reduced the harmonic 1 phase to −0.5690 microradians and lag to +0.2733 in the table's units. Momentum changed to −9.336. The alternative regulator affects both the uniform mode and the other long waves.

## Why the displacement comparison can fail

Removing only the zero mode leaves the gradients intact. In the same reference case the remaining lag was +0.01450 for harmonic 1 and +0.01277 for harmonic 5. The ray estimate then missed by 26% and 34% respectively. The two terms in the displacement prediction largely cancel. This sensitivity is hidden in the main comparison because the mean term dominates. The phase and momentum still agreed within 1% for these controls.

Extending the launch from eleven to thirteen bins per direction changed all three terminal responses by less than 0.0005%. Omitting the edge diagonal correction changed the harmonic 5 impulse by 0.273%. Six direct signed two-channel time-stepping checks agreed with the temporal response factor within $1.1\times10^{-7}$ relatively. The measurements concern prepared wave packets, the selected band and the weak-field limit. They leave finite-amplitude capture and orbital stability open.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `python3 check.py`. Python 3 and a C++17 compiler suffice. A clean repeat reproduced results.json byte for byte. Case fields are reciprocal ε, harmonic, sites per axis, spectral half-width in bins, interaction control and regulator b. Control 1 is the full edge derivative, 0 omits the diagonal correction and 2 removes the uniform mean. Trace entries include both wave and ray results at quarter intervals.

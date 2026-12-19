# What can one detector learn from a Gaussian clock crossing?

A calibrated local clock lets one sensor recover speed and the moving clock's proper-time rate from the pulse width, even with unknown detector gain. Recovering winding magnitude also requires information about physical amplitude. Exact waveform aliases persist at arbitrarily high signal quality.

## The observable trace

Use the continuum logarithmic Gaussian from the moving-clock experiments with α = 0.1, compact length 12 and unit limiting speed. For physical peak amplitude A and winding r, the rest frequency obeys

$$
ω^2=1.3+D r^2-2α\log A,\qquad D=(π/6)^2 .
$$

The amplitude term follows from rescaling the field in its logarithmic force. At one fixed spatial point and one fixed internal angle, the boosted pulse crossing the detector head-on gives

$$
Y(n)=GA\exp[-b(n-n_0)^2/2+i(f(n-n_0)+φ)],\quad
b=α(γvs)^2,\quad f=γωs .
$$

Here G is the unknown constant positive gain, n the detector reading, s the duration per detector unit and $γ=(1-v^2)^{-1/2}$. The unknown phase absorbs the internal angle. We assume positive rest frequency, a known Gaussian shape and enough sampling to unwrap phase. Neither velocity sign nor winding sign is identifiable.

When s is calibrated, $γ=\sqrt{1+b/(αs^2)}$ and $|v|=\sqrt{1-γ^{-2}}$. The detector sees the carrier frequency multiplied by γ. Along the moving center the carrier advances at $ω/γ$ per unit laboratory time. Given constant motion, an interval of Δn detector units corresponds to moving-center proper time $sΔn/γ$. The detector observes the pulse locally and infers this rate from the model.

## Three histories with the same trace

Start with winding zero. Set $H=\exp[D/(2α)]=3.938415$. Change the winding magnitude to one, multiply A by H and divide G by H. Both the rest frequency and observed peak are unchanged. Thus even calibrated detector time cannot distinguish these two preparations. With equal priors on this pair, any decision rule succeeds at most half the time in expectation.

If G is known and the crossing passes through the center, the observed peak determines A. Equivalently one could supply an independently known launch amplitude. Then

$$
r^2=\frac{[f/(γs)]^2-1.3+2α\log A}{D}.
$$

An unknown transverse offset breaks the gain-based solution. With the same G, the larger-amplitude preparation at offset $\sqrt D/α=5.236$ loses exactly a factor H in amplitude under the transverse Gaussian. The numerical trace difference stayed below $6\times10^{-15}$.

If detector time is also uncalibrated, the gain-free and time-unit-free ratio is $f\sqrt{α/b}=ω/|v|$. Keep A and G fixed and change winding zero to one. Choose $v'=vω_1/ω_0$ whenever subluminal and $s'=sγv/(γ'v')$. This preserves the whole trace. In one simulated pair speed changed from 0.513 to 0.562 and proper time per detector unit from 0.900 to 0.762. The largest difference among all noiseless three-way aliases was below $6\times10^{-15}$.

## Blind test with finite calibration errors

Generate 500 matched triples. Draw starting speed uniformly from 0.33 to 0.59 and s from 0.88 to 1.12. Draw log amplitude and log gain uniformly within ±0.45 and ±0.4 respectively, crossing center within ±1 and phase over a full turn. Each trace contains 81 complex readings at intervals of 0.25 from −10 to 10. Add independent Gaussian noise to both quadratures. Supply calibration readings for s and G with independent Gaussian errors on their logarithms. Shuffle the traces and fit each in isolation. The fitter receives no spatial neighbors, internal angle samples, trial parameters or matched-triple membership.

Fit a quadratic to log magnitude and a line to unwrapped phase. Choose winding magnitude one when the inferred squared winding exceeds 0.5 and zero otherwise. At noise standard deviation 0.02 per quadrature, speed and rate errors below are root mean squares over the 1,500 records.

| Log time calibration SD | Log gain calibration SD | Speed error | Error in 1/γ | Correct magnitude |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0.00360 | 0.00220 | 1500 |
| 0.02 | 0.10 | 0.00780 | 0.00470 | 1499 |
| 0.05 | 0.30 | 0.01871 | 0.01105 | 1311 |
| 0.10 | 0.60 | 0.03571 | 0.02112 | 1070 |

With exact s but unknown G, assuming unit gain got 1,000 of 1,500 right. It missed all 500 higher-amplitude aliases. The speed and proper-rate estimates were unchanged. In a separate control with known unit launch amplitude, random gain and exact time calibration, the detector recovered all 1,000 winding magnitudes at the same noise level.

These are synthetic observations of exact continuum solutions. The experiment tests identifiability under the boost law assumed in the generator. It supplies no independent validation of Lorentz symmetry, pulse stability or performance on mixed harmonics.

Run python3 run.py to generate results.json. A clean repeat reproduced it byte for byte.

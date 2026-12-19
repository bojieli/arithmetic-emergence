# A delayed probe measures the generated scalar field

At distance 40 the unforced source changed the signed phase of a later probe by **−5.16 × 10⁻⁷ radians**. Retaining only the neutral field at probe launch preserved 96.1% of the shift. Removing it left 3.9%. The plane-wave forecast underestimated the magnitude enough to fail the preregistered test. At the nearest distance the charged tail still produced substantial contamination.

## Preparation and readout

Use the R110 interaction with γ = .001, an upper-branch harmonic-1 source of width 7.5 and a lower harmonic-2 probe of width 5. The source amplitude .09246186 is ten times the R110 equal-energy example, making its neutral field larger compared with direct odd-in-source leakage. It evolves without drive, damping or neutral compensation for 320 ticks. We then add the two time slices of the probe of amplitude .01. The launch is externally prepared. The detector is outside the source's original compact support.

The observer sums the second counter harmonic weighted by its magnetic cell on a ball of radius 1. The positive-probe phase is minus the argument of the ratio to the same probe without a source, corrected for the initial phase difference. A second readout first takes the half-difference of opposite probe signs, rejecting additive leakage. Both readouts therefore compare separate trajectories. We averaged ticks 33–40 after launch. These are deterministic signal changes, with no measurement-noise model.

At distance 40 the positive-probe shift was −5.1584 × 10⁻⁷ radians and the opposite-sign paired shift was −5.1607 × 10⁻⁷. The latter detector retained 77% of its initial amplitude. The paired shift changed by less than 10⁻⁸ relative on increasing the box from 800 to 1,000 sites per axis. The x,y joint inversion was retained, and both signs of the W axis were evolved separately to permit a single off-center probe. This checks box dependence at the primary separation.

## Which part of the source produced the response?

The source field at injection has a counter-neutral part P and a charged part I−P. Applying each projection to both source slices just before adding the probe provides intervention controls. The neutral-only shift was −4.9585 × 10⁻⁷ radians, the charged-only shift −2.0215 × 10⁻⁸. At zero coupling the intact source produced −2.0214 × 10⁻⁸. The agreement identifies a small direct background contribution at this distance.

Reversing source sign changed the phase by 7.83%. Halving source amplitude gave one quarter of the signal to within 3.92%. Halving the probe amplitude changed the paired result by less than 10⁻⁷ relative. Moving the injection to tick 280 changed the shift by −3.16%, and tick 360 by +7.10%. No excursion guard triggered.

## Where the model prediction fails

We used the analytic source strength J₀ from R111, frequency ω₂ of the resting lower carrier and mean elapsed time 7.3. The plane-clock estimate −ω₂ γ J₀ × 7.3 / (4π c² d) gave −3.8114 × 10⁻⁷ radians at d = 40. The actual paired magnitude exceeded it by 35.4%, beyond the 25% tolerance. The aperture mean of the source-only field was within .82% of the predicted potential. Even the neutral-only response was 30.1% above the plane-wave estimate. This motivated the separate finite-probe calculation and new width tests in R122.

The paired positive-coupling shifts at d = 32, 40 and 48 had decreasing magnitudes 8.81, 5.16 and 4.13 × 10⁻⁷ radians. But distance times the shift at 32 exceeded the reference magnitude at 40 by 36.6%, again missing the 25% criterion. The zero-coupling shift accounted for 29.1%, 3.92% and .293% of the respective magnitudes. Direct overlap matters particularly near the source.

## A diagnostic across different laws

For any measured difference F define E = [F(+γ)+F(−γ)]/2 − F(0). This removes contributions independent of γ and odd in γ. It does not represent a measurement available to one observer living under a fixed law. Multiplying E for the phase by d gave −2.005, −1.989 and −1.994 × 10⁻⁵. Multiplying E for the axial phase slope by d² gave 1.886, 1.905 and 1.803 × 10⁻⁵. The intensity centroid analogue times d² was −1.803, −1.774 and −1.859 × 10⁻⁴.

The centroid is the first spatial moment of second-harmonic intensity in a ball of radius 15. With opposite probe signs we pool the two intensities before taking the moment. At d = 32 the raw coupled centroid shift was 91% accounted for by the zero-coupling response. Even a clean centroid difference is a finite-window shape measurement. The calculation does not establish acceleration of a stable object.

## Replay

Use `sh replay.sh`. For reacquisition use `sh launch.sh NAME` for the nine names in cases.py. The binary order follows trials(). Each trajectory has 41 frames of 11 little-endian doubles. The first two numbers are the local second-harmonic intensity sum and signed first moment. Each of the following three triples contains the real and imaginary weighted harmonic sums and the mean neutral residual, at offsets −2, 0 and +2. Trial mode 0 means no source, 1 intact, 2 neutral only and 3 charged only. The probe sign zero supplies the source-only control.

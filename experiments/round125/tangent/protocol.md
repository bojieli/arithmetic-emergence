# Tangent prediction for the delayed scalar clock

## Design

R122 cubic results were inspected. The broadest probe's aperture centroid disagreed with the smooth Gaussian forecast by more than 25%. R121 near-axis width-5 records are also known. Investigate how much the actual taper and discrete evolution change the response. Use no GPU measurement to set the amplitude or spatial dependence of the field. The designed blind challenge uses widths 4.5 and 8.5 at distances 44 and 56, in the affine law at N800 with the original harmonic-1 source at tick 320. Keep the R122 readout and both probe signs as well as neutral-only and zero-coupling controls. Freeze predictions for the four blind points before acquiring any. The existing six widths at 48 are diagnostics. Distinct parameter settings in one deterministic simulation family are not independent statistical observations.

## First variation

Project the exact charged linear wave operator L to counter harmonic two. Its y-neighbor phases are exp(±4πix/5) in microscopic integer x. Keep the full lattice, carrier eigenvector and initial phase, and approximate the neighboring scalar profile at probe displacement W by δ eₙ B, B=1−W/48, δ=γJ₀/(4πc²d) and eₙ the R109 neutral periodic mode. B at another d has slope −1/d. Odd response scales by 48/d, even response stays fixed under this change. With gₙ=2+.04(f′ₙ−L), free amplitude a, derivative h with respect to δ and both derivative launches zero,

aₙ₊₁ = gₙ aₙ − aₙ₋₁,

hₙ₊₁ = gₙ hₙ − hₙ₋₁ + .04 eₙ [2B L aₙ + Σᵣ cᵣ (Bᵢ−Bᵢ₊ᵣ) aₙ,ᵢ₊ᵣ].

The sum needs only the two positive and two negative W links. This is the exact first variation of the affine edge law at fixed linearly varying scalar profile. It also gives the corresponding cubic linearization without the log interaction. Ignore probe back reaction, source evolution, potential curvature and the difference between raw and smoothed neutral fields. Use centered spherical apertures weighted by the actual magnetic cell for phase and offset apertures at ±2 for slope. The intensity centroid is the derivative of the normalized first W moment in a ball of radius 15. Use ticks 33 through 40.

## Checks

Compare an actual launch tapered between 2.5 and 3 widths with an untapered Gaussian, and bound sensitivity to the CPU domain by enlarging its diameter from 60 to 68 for the widest diagnostic. Use zero exterior values. Require <1% change in all three observables. Require agreement within 10% between the coupled affine probe phase and its prediction at every blind point and <15% relative RMS discrepancies for the two gradient observables. Check whether the tapered model improves on the R122 continuum prediction, reporting each measure separately even when it worsens. Report how far neutral-only and zero-coupling controls lie from the main response. No fitted coefficients or normalization by measured scalar gradient.

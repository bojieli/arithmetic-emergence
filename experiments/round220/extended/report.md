# Extending the preparation restores a measurable counter signal

The single-site four-update signal in R214 shrinks rapidly with resolution. At a fixed physical interval, a synchronized pulse repeated every fifth X and Y site retains a nonzero response. On twelve generated field samples the simple static calibration recovered the average interaction within .336%. This estimate depends on preparation. Other field profiles can defeat it.

## What is physically different?

At a prepared site launch the counter vector A(2,−½,−½,−½,−½) on both slices. Repeat every fifth cell in X,Y and every W coordinate inside |X|,|Y|≤20 and −20≤W≤56, periodically. At X=Y=0 and W=0,12,24,36 measure

    D = (q₁+q₄−q₂−q₃)/(√5 A)

after four units of time, or 20d updates. This requires a known spatial pattern, an elapsed-time calibration and simultaneous access to four counter channels. The pulse is infinitesimal. A separately prepared charge source generated the neutral background, then was removed on both slices at time 56. The neutral field evolved without further driving. In this limit we can superpose the separately propagated cosine harmonics because their feedback is quadratic in A.

The fifth-link operator annihilates the interior periodic launch. At fixed prescribed neutral history the probe can travel at most five cells per update. During this interval the listed support covers every receiver's causal domain. At d=1 and 3 the finite and fully periodic preparations gave identical detector records. The three-dimensional vacuum traces agreed with independent five-cell propagation to 6.78×10⁻¹⁵.

## Why the amplitude survives

For a homogeneous background, the return is a weighted sum over the transverse band frequencies. The extended launch suppresses short axial structure. In the smooth-time limit write D₀(t) for the difference of the two localized transverse returns on the magnetic torus. A uniform p=γS/√(1+S²) rescales its transverse operator by 1−2p. Consequently the detector slope at zero bias is −t D₀′(t). At time four the independent moment calculation gives D₀=.012641806 and slope −.080104277. Direct cell evolution at d=96 gives .012662729 and −.080224488. These are limits for the uniform preparation.

## Generated fields

Calibrate by dividing the difference from vacuum by the predicted static slope. Compare with the independently recorded transverse patch interaction averaged over the interval with eₜ² weights. The largest relative errors over the four distances were .188%, .302% and .336% at d=1,2,3. At the center the corresponding signal changes were −4.067, −3.126 and −2.952 in units of 10⁻⁷.

For independent counter errors σA with a separate equally noisy vacuum reference, the contrast standard deviation is √(8/5)σ. The most restrictive upper limit on σ for ten-sigma resolution at d=3 is 1.12×10⁻⁸ across the four tested sites, compared with order 10⁻¹⁷ for the R216 four-update measurement. This comparison changes both duration and spatial preparation. No timing jitter, synchronization error or launch uncertainty was included. R222, R224 and R230 show why good recovery on these fields cannot imply an exact clock law for arbitrary backgrounds.

Run `sh replay.sh` for the primary records and `sh continuum.sh` for the independent moment calculation. Both use Python 3.

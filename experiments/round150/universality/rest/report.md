# A 32-fold increase in coupling gives 1024 times the resting response

Only γ changed relative to R131/refined's blended interaction. The scalar source term is proportional to γ and the leading response to that scalar also carries one factor of γ. With γ=.032 we predicted the scalar gradient would increase by 32 and the velocity and displacement changes by 1024 compared to γ=.001.

At ε=1, the resting lower harmonic-2 packet acquired a velocity change −4.29439 × 10⁻⁷ and the upper packet +7.97858 × 10⁻⁸. At ε=.5 the changes were −3.95138 × 10⁻⁷ and +1.92327 × 10⁻⁸. The ratio of measured response to the scaled weak response deviated from one by at most 9.29 × 10⁻⁶ for velocity, 2.02 × 10⁻⁵ for displacement and 7.70 × 10⁻⁶ for the gradient across the two volumes and half-source control. All static finite-packet velocity errors stayed below 15.71%.

The upper probe continued to accelerate outward. Neutral-only source projection at ε=.5 still failed the 5% criterion, changing the responses by 5.94% and 5.71%. Both coarser projections passed. Increasing the physical side length from 120 to 128 changed velocity by at most 1.52%. Halving source amplitude recovered one quarter of the response to 7 × 10⁻⁶ relative. Source-free velocities were below 6 × 10⁻¹² of the signal. Charge drift and current identity errors were below 10⁻¹⁵ relative and 3.90 × 10⁻¹⁵ absolute respectively.

These findings concern a finite interval, one prepared source, a resting probe in a distinct harmonic and two spacings. Increasing the coupling improves numerical detectability. It does not resolve the band dependence of the response.

Run `sh replay.sh` here with Python 3. Reacquisition uses `sh launch.sh KEY` for blend1, blend2, blend1large, blend2large and blend2half on the configured CUDA host. The per-run JSON files retain R131's weak reference as a denominator. Use summary.json for the correct strong-coupling normalization.

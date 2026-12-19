# Delayed multiplication with two spatial frequencies

In a uniform period-p cell with the original arithmetic shift, the first input supplies a counter modulation cos(2π(z−by)/p). The waveform has no x dependence. After two ticks at p=5 or three at p=7 the second input adds cos(2π(ax+j)/p) at a controllable phase j. Both perturbations have amplitude ε, and the undisturbed initial amplitudes on both frames equal one. No initial state uses both inputs. The field evolves under the revised scalar rule at H=1. Because the data repeat each p sites and are uniform along W, the long spatial differences vanish identically.

The receiver reads one tick after the second input. It extracts the cosine component over counter z, at y=0, summed over x. For each j it measures the joint signal minus the two individual responses plus the background. At this tick all linear contributions cancel. Only the local nonlinear difference remains. The receiver uses the phase of the first Fourier coefficient over j and rounds to a multiple of 2π/p. It abstains for magnitude below 10⁻¹⁴. The readout uses p phase trials, four histories per setting before sharing controls, a distinguished transverse line and a counter-sensitive detector.

## Why a product appears

Let ω=exp(2πi/p). Under the change x′=x−b, z′=z−by a Y step adds x′ to z′. The first preparation becomes the b=0 preparation. The second input's phase becomes a x′ + j + ab in units of 2π/p. The line y=0 preserves z. Summing over a complete period of x therefore gives

$$S_j(a,b)=S_{j+ab}(a,0),\qquad \widehat S_1(a,b)=\omega^{ab}\widehat S_1(a,0).$$

This argument is exact for the configured initial states and receiver, including finite amplitudes. Reflection (x,y)→(−x,−y) leaves the b=0 problem invariant up to j→−j. Thus the reference coefficient is real. Its sign and whether it vanishes are separate dynamical questions. The argument also permits testing longer delays without assuming sign stability.

## What was measured

At ε=0.01 the phase decoder recovered all 25 and 49 signed pairs at periods five and seven. Weakest magnitudes were 5.70×10⁻¹⁰ and 1.39×10⁻¹¹. Both amplitudes 0.001 and 0.05 also recovered every pair. Reversing the twist reversed every product. Removing the twist, suppressing short links, skipping the initial evolution or averaging over y all left just the a=0 cases readable. Linearizing by removing the log force gave only abstentions. This tests arithmetic in extended uniform inputs. No localized carrier or persistence is demonstrated. Run python3 run.py.

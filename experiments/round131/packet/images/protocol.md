# Is the transverse return a finite-volume image?

The M500 lower W trajectory showed an aperture rebound around tick 3,600 after a smaller value at 2,400. The sparse spectral prediction already showed a transverse RMS about 6.38 times launch at 7,232, and M320 had a peak field increase near tick 1,600. Only the first 1,600 updates on M320 and no M400 data have been simulated so far. None of these earlier observations distinguish half-period translated images directly.

Use the same lower W launch q=.16, width 9.5, amplitude .2 and R129 law on 320²×640 and a held-out 400²×800. For each box compare γ=.001 to zero through the nearest eighth tick to the first quadratic full recurrence. Keep the same affine stop criterion. The transverse band curvature at the central momentum is H=27.63408 in frequency per squared lattice phase. Quadratic propagation across a transverse torus of m sites multiplies mode l by exp[−iπ(tick/N)l²], N=m²/(2π·.2·H). At N this is exactly translation by m/2. At N/2 the even and odd modes acquire phases 1 and −i, so this approximation makes two equally weighted shifted copies along each axis. At 2N it returns to the initial transverse location. These are approximate intensity predictions because the actual carrier occupies a finite band, multiple cells and a distribution of velocities.
 
In a diagnostic-only variant of packet.cu, integrate |ψ|² over every axial position. Record the first two cosine moments in both transverse dimensions and mass fractions in the four quadrants nearest (0,0), (m/2,0), (0,m/2) and (m/2,m/2), splitting ties equally. At the nearest eighth ticks to N/2, N and 2N test the following for each sign and size.
 
* At N/2, each quadrant fraction should be within .10 of .25.
* At N, expect both first moments below −.35 and more than half the mass in the opposite quadrant.
* At 2N, expect positive first moments and more mass near the origin quadrant than opposite. We have no expectation of full profile recovery.
* At these three times the coupled and free quadrant fractions should agree within .01. A coupled-only return would count against the finite-volume interpretation.
 
Check whether the time of the most negative average first moment in [.75N,1.25N] follows the squared length ratio (400/320)² within 10%. The holdout size is independent of the fitted curves. No parameters have been fit to an image profile. The analytic model uses the linear curvature and the actual transverse lengths. A failure is retained. Do not infer an infinite-volume recurrence.

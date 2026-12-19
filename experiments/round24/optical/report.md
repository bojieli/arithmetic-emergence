# Can a closed-loop phase identify its physical source?

A single probe can respond identically to two different combinations of electromagnetic flux and geometric shear. Changing just the internal harmonic breaks this ambiguity in the models tested here.

## Exact finite translation

Take a ring with an internal cyclic label $z$ of period $p$. Traversing edge $j$ increases the label by $t_j$ sites and adds electromagnetic phase $qφ_j$ for integer charge $q$ in elementary units. Compare the transported amplitude with the local harmonic $e^{2πirz/p}$ at the destination. The signed one-turn phase after removing dynamical phase is

$$H_{qr}=qΦ-rS\pmod{2π},\qquad Φ=\sum_j φ_j,\qquad S=2π\sum_j t_j/p.$$

The two terms enter with opposite signs because the comparison divides by the destination harmonic. Both totals survive arbitrary periodic changes of phase reference and label origin. In 800 random rings the direct transport error in the complex phase was below $1.6×10^{-14}$.

For probes restricted to $q=r$, simultaneously increasing $Φ,S$ by any multiple of $2π/p$ leaves every observation invariant. More turns, reversal and simultaneous conjugation preserve this ambiguity. For the pair $(1,1),(1,-1)$, a simultaneous half turn remains invisible for even $p$. All four tested even periods gave exactly two solutions for this pair. Integer response matrices with determinant $±1$ have integer inverses, so inversion works even for wrapped angles.

Measure $(1,0)$ and $(1,1)$ independently on the same ring. Then $Φ=H_{10}$ and $S=H_{10}-H_{11}$. A neutral internal mode $(0,1)$ supplies a check $H_{01}=H_{11}-H_{10}$. A neutral zero-mode photon has zero response under this transport law. These probes require independent physical preparation and calibration of charge and harmonic.

With independent Gaussian noise of standard deviation $σ=0.02$ radians on each of the two measured phases, the angular error in S has RMS near 0.0283 rad. Rounding to the nearest shift succeeds with probability $\operatorname{erf}(π/(2σp))$ up to negligible full wraps. In 30,000 synthetic trials per period, success fell from 100% at 12 sites to 98.09%, 43.53% and 11.10% at 48, 192 and 768 sites. The corresponding predictions were 100%, 97.93%, 43.71% and 11.50%. Resolving adjacent integers requires improving angular precision with refinement.

## Mixed derivative from round 22

The earlier lattice has a different finite-spacing law. Set $h=1/n$, $p=12n^2$, $N=Ln$, $J_r=\sin(2πr/p)/h^2$, $θ_r=\arctan(ρhJ_r)$. Apply a uniform electromagnetic connection along the base ring. The forward coefficient and the oriented phase become

$$U_{qr}=(1+iρhJ_r)e^{-iqΦ/N},\qquad H_{qr}=qΦ-Nθ_r.$$

For $(1,1)$ replacing $(ρ,Φ)$ by $(-ρ,Φ-2Nθ_1)$ leaves U exactly equal. The conjugate hop and all on-site terms also agree. This gives identical dynamics even with the same local logarithmic nonlinearity confined to this mode. Dispersion can still constrain the magnitude of shear. The ambiguity concerns its sign and the associated flux.

For a numerical readout, use the linear ring and add a known flux $β$. For unit charge, explicitly minimize the squared frequencies $1+C+2[1-\operatorname{Re}(U e^{2πij/N})]/h^2$ over all $j$, evaluating U at the new flux. Write $C=4\sin^2(πr/p)/h^4$, $R=|U|$, $F=1+C-2ρ^2J_r^2/(1+R)$. The minimum equals

$$F+4R\sin^2(d/(2N))/h^2,\qquad d=|\operatorname{wrap}(H+β)|.$$

Given independently calibrated F and R, invert for d at $β=0,π/2$. The two cosines give $\cos H,-\sin H$. A lone minimum at zero flux would lose the sign.

Use lengths 25 and 26, fluxes 0.37 and −0.91 radians, and common $ρ=0.5$. Compute $D_L=H_{10}-H_{11}$ separately at each length. For $|ρ|≤1$, the increment $nθ_1$ has magnitude at most $π/6$, so wrapping $D_{26}-D_{25}$ recovers it uniquely. Thus

$$ρ=\tan(\operatorname{wrap}(D_{26}-D_{25})/n)/(hJ_1).$$

At seven resolutions from $n=2$ to 128, the maximum phase reconstruction error was below $1.7×10^{-9}$ radians and shear error below $4×10^{-10}$ in noiseless scans. The matched hops differed by at most $2.3×10^{-16}$. At length 25 the $(1,0)$ phase difference reached 0.52358 rad at the finest spacing. For $(2,2)$ the predicted phase difference fell from 0.63233 to 0.000110 rad. Its leading term scales as $h^2$ because $θ_2-2θ_1=O(h^3)$. Relying on that difference would use a finite-spacing effect that disappears in the continuum.

These are numerical identifiability tests of prescribed static connections. Neither the preparation of independent charged modes nor the Maxwell field equations follow from these observations. A different interaction with the same dependence on q and r would require additional dynamical tests.

Run `python3 run.py` to regenerate `results.json`. The standard-library simulation uses seed 17877. The noise test covers direct phase measurements only. The spectral inversion assumes exact frequency data and supplied calibration constants.

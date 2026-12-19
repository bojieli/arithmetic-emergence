# R1230 · A finite lifetime for concentrated free clocks in a fixed window

**At T=256 both R1223 masses can keep 80% of their free energy within radius 24 at both endpoints. At T=2000 this is impossible for any initial packet, even allowing unlimited bandwidth and both frequency signs.** The central mode alone must also drop below 50% at one of seven evenly spaced times through 2000. The latter conclusion concerns that mode's own energy. The corresponding combined 50% question remains open.

Take the free continuum equation q_tt=c²q_xx−m²q on the whole line with c=√.95. The masses are the [ordinary and central frequencies](../../round1218/central/report.md) .415626938 and .359435671. Let p=q_t. Retention is the fraction of the integral of |p|²+c²|q_x|²+m²|q|² inside [−24,24]. The [protocol](protocol.md) tests the lesser of two endpoint fractions. The seven-time extension was added after examining endpoint optimizers.

| Mass | T=256 constructive lower | T=256 upper | T=2000 upper | T=2000 seven-time upper |
|---|---:|---:|---:|---:|
| Ordinary | .83920 | .87811 | .64161 | .52221 |
| Central | .80908 | .85471 | .63171 | .49671 |

These are outward rounded certified bounds (`certificate.log`). The upper bounds apply to weighted averages of the sampled fractions, so they apply to their minimum and to any fixed energy mixture of the modes with the corresponding weighted bound. For an initial fraction .99 at T=0, the final fraction at 2000 is at most .29322 ordinary or .27342 central. All results assume a fixed window in the rest frame. No claim concerns nonlinear binding, a periodic return, a lattice cut-off, arbitrary moving windows or a lasting pulse.

## Whole-line proof

Use the pair of local spinors (p±cq_x,mq). The average of their pointwise squared norms equals the stated density, including for complex q with both temporal signs. The plus spinor evolves by the skew-adjoint generator

    H = [ c∂x   −m  ]
        [  m   −c∂x ].

The minus spinor is equivalent by reflection. Write P for restriction to the fixed window. Stacking √wᵢ P exp(tᵢH) with positive weights of sum one yields an observation operator. Its squared norm bounds the weighted retention of either spinor and hence of q. Its output Gram matrix has diagonal wᵢ I and off-diagonal operators √(wᵢwⱼ) P exp((tᵢ−tⱼ)H) P*. For two equal weights the norm of the Gram matrix is (1+‖P exp(TH)P*‖)/2. This step needs no global frequency projection.

Since H²=c²∂xx−m², the propagator is (∂t+H) applied to the scalar sine kernel J₀(mj)/(2c) inside |x−y|<ct and zero outside before differentiation. Here d=(x−y)/c and j=√(t²−d²). Substituting into KG and integrating across the two characteristics gives zero initial displacement and unit delta initial velocity. Every positive time difference used here exceeds 48/c. The characteristic delta terms therefore vanish on the observed square. The smooth surviving matrix kernel is m/(2c) times

    [ −(t+d)J₁(mj)/j    −J₀(mj)       ]
    [     J₀(mj)         −(t−d)J₁(mj)/j ].

The opposite block is the adjoint. At fixed radius this kernel decays as O(T⁻¹ᐟ²) by the large-argument Bessel estimate, giving the asymptotic upper bound 1/2+O(T⁻¹ᐟ²). The explicit certified numbers use the kernel directly. [dirac.py](dirac.py) estimates its norms, and [optimal.py](optimal.py) searches weights. The certificate uses weights proportional to (22,12,11,10,11,12,22) for seven times. Optimality of the weights is unnecessary.

## Numerical certificate

[certify.py](certify.py) uses 480-bit Arb balls and 22-point Gauss–Legendre rules per window. The central mass is enclosed by bisection on the reflection-even Harper tridiagonal determinant. The first two leading minors there are positive, giving a positive eigenvector and the lowest eigenvalue. For a proposed upper a, diagonal congruence reduces the test to positive definiteness of diagonal blocks (a/wᵢ−1)I with negative unweighted kernel blocks off diagonal. Every LDLᵀ pivot is strictly positive.

For completeness, bound the difference from the continuum operator. In each complex spatial coordinate take the Bernstein ellipse for [−24,24] with log radius η=1.3. Set r=48 cosh(η)/c and h=√(t_min²−r²). Throughout the product ellipse |d|≤r, Re j≥h and |Im j|≤r²/(2h). The integer-order Bessel integral gives |Jₙ(mj)|≤exp(m|Im j|). Thus each kernel entry has bound M=m(t_min+r)exp(mr²/(2h))/(2ch). The tensor Chebyshev series truncated below degree n=22 per variable has error at most 8M exp(−nη)/(1−exp(−η))² by the coefficient bound and summing both tails. Its operator matrix acts only on polynomial inputs and outputs except for the constant diagonal identity blocks. Gauss quadrature is isometric there by exactness through degree 2n−1. The complementary diagonal spectrum is bounded by the largest weight. For each of the continuum and quadrature errors multiply the entry bound by 2·48 for two components and window length. The matrix of weight factors has norm one. The log (`certificate.log`) includes the resulting additions for both approximations, all below .000002.

## Band-limited optima and explicit witnesses

For sign s=±1 and ω=√(m²+c²k²), the normalized spectral energy vector is (−is,m/ω,ick/ω)/√2 times exp(ikx−isωt). The signs are orthogonal at fixed k in the whole-line energy. Inside a window the cross terms remain. [finite.py](finite.py) builds the average observation matrix at ±T/2. The top eigenvalue is attainable for the lesser endpoint because conjugating the midpoint spectral coefficients exchanges endpoint fractions by spatial reflection and complex conjugation with component signs. The averaged kernel is real, so a real top vector suffices.

| T | Bandwidth K | Ordinary + | Ordinary ± | Central + | Central ± |
|---:|---:|---:|---:|---:|---:|
| 256 | .125 | .85029 | .85278 | .82521 | .82529 |
| 256 | 1/3 | .86238 | .86596 | .83954 | .84104 |
| 256 | 1 | .86831 | .87382 | .84490 | .84840 |
| 2000 | .125 | .61830 | .61955 | .60874 | .61055 |
| 2000 | 1/3 | .62975 | .63167 | .61964 | .62239 |
| 2000 | 1 | .63438 | .63797 | .62386 | .62874 |

These are double precision estimates (`finite.csv`). The frequency ellipse imaginary semiaxis is b=m/(2c), giving |Im ω|≤cb. For an ellipse with log radius η and integrand bounded by M, relative to uniform measure the Gauss error is at most 4M exp(−2nη)/(1−exp(−η)) by Chebyshev truncation. The code sizes frequency and position grids by this estimate on the output and input Gram kernels respectively, with the phase bounds exp((cT+48)b) and exp(48K sinh(1)) for bandwidth K. Adding 20 frequency and 10 spatial nodes shifts peaks below 2×10⁻¹³. The T=2000 both-sign K=1 endpoint optimizers retain only .221 and .193 at midpoint. A split between an outgoing packet and an incoming packet can score well twice.

A certified positive-frequency witness at T=256 uses q̂=exp(−18²k²/2) cut to |k|≤.25 at midpoint and p̂=−iωq̂. Integrate the energy kernel (ωω′+m²+c²kk′) sin(24(k−k′))/(π(k−k′)) times both envelopes and cos(128(ω−ω′)), dividing by the integral of 2ω² times the squared envelope. The certificate integrates both signs of time identically with 108 Gauss points per variable and the preceding ellipse bound at η=.4. The window sinc factor is bounded by its Fourier integral, and the two-variable error by two successive one-variable errors. The positive-frequency restriction thus suffices to reach .8.

## Relation to the earlier experiments

Direct packets (`packets.csv`) use the R1223 rotation p=−imq at Gaussian focus. Its negative-frequency energy fraction at W=12 is .000065 ordinary and .000114 central. Focusing at launch gives .49975 and .44181 at 256, then .07030 and .06063 at 2000. Focusing W=18 at 128 gives .83898 and .80914 at both endpoints. A separate exploratory calculation (`focus.csv`) uses W=18 at free time 132.5 and the R1223 transformed slices at intervals of eight laboratory units through 256. The mixed linear packet retains at least .814 in those samples for either pulse sign. This assumes matching transformed initial data including the tails. No nonlinear launch was attempted.

A packet centered at very high positive k has group speed approaching c and dispersion approaching zero. For a moving window at speed c, modulating a localized envelope to arbitrarily high k defeats a uniform decay theorem for any fixed finite time. Such waves leave a stationary window. The proof above excludes the light-front singularity by spatial separation from the characteristics. It also explains why transplanting the bound to a finite-difference lattice, with other slow modes near the band edge, requires a new argument.

Run `sh replay.sh` here. It uses the repository NumPy/SciPy environment and cached Python 3.13 with python-flint 0.9.0 for certification. [Packet integration](packets.py) and [focus check](focus.py) use independent Fourier quadrature and the latter imports the archived R1223 continuum calculation.

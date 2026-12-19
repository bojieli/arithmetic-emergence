# R363. Hamiltonian, symmetry and numerical methods

## Same field at every site

Let x,y,w be ordinary periodic lattice coordinates and z a label modulo five. Primitive steps X,Y,W increase the corresponding ordinary coordinate by one. Y also increases z by x modulo five. X and Y periods are multiples of five. For each shift U put

    V=U⁵,   D=.12 U⁻⁴ + .96 U − .08 U⁶,
    L=Σ[(2−V−V†)/25 + 2−D−D†].

All axes use the same weights. No component is projected out. The solver applies the three spatial stencils directly to all five labels. The elementary step in y of length j includes a label offset jx. The short interpolation multiplies a Fourier component with U eigenvalue e^(ik) by a factor of squared modulus 1−.0384(1−cos5k)², so each term 2−D−D† is positive semidefinite. The long-wave axial stiffness has quadratic coefficient one.

Use the [R362 Hamiltonian](../../round362/generated/derivation.md)

    H = ½Σ c(q)²p² + ½ qᵀLq,   c(q)=exp(a tanh q),   P=c(q)p,
    q̇=c(q)P,   Ṗ=−c(q)Lq.

A canonical displacement Q has derivative dQ/dq=1/c(q). We used a=1, with a=0 for the exact linear control. Initially q=0 and P is a sum of two compact velocity packets with disjoint support. Neither has a traveling axial carrier. There is no other force.

Each envelope at axial center d is the product of f(x)f(y)f(w−d), where f(s)=cos⁴(πs/20) for |s|<10 and zero elsewhere. The carrier is an eigenvector indexed by x mod 5 of

    diag(4−2 cos(2πrx/5)) − X_cell − X_cell†,

times cos(2πrz/5) at the source and sin(2πrz/5) at the probe. Here X_cell is a cyclic shift on the five-site x cell. Eigenvectors are sorted by ascending eigenvalue from index 0, symmetrized to enforce the intended x parity and rescaled so the unwindowed carrier has unit RMS over the 25 x,z values. The initial axial centers are 0 and 24 except in the specified distance and opposite-side controls. RMS velocity scales multiply the two carriers. Initial source energy E is the kinetic energy of that packet divided by five labels. It varies slightly with carrier and the window's position inside the x cell. The point estimate uses E measured from each launch.

## What the two reflections guarantee

Let B and C denote source and probe velocity scales, and let R(B,C,t) be the difference of q at labels z and −z at x=y=0 and w=d. The graph stiffness commutes with the maps

    S(x,y,w,z)=(x,−y,w,−z),    T(x,y,w,z)=(−x,−y,w,z).

For S the Y shift reverses. For T both X and Y reverse. Every shift appears with its inverse in L. The local kinetic factor commutes with either permutation. Thus the full nonlinear flow is equivariant under both S and T.

S preserves the source and reverses the probe, and it exchanges the two labels at the detector. Consequently R(B,−C,t)=−R(B,C,t). In particular the source alone produces no detector signal. This allows nonlinear terms proportional to BC.

In the follow-up source, the x vector is odd while the probe remains even. T then changes B to −B, fixes C and leaves both detector sites fixed. Hence R(−B,C,t)=R(B,C,t). With this preparation the source effect starts at order B² for a regular finite-time response. Both statements hold for exact arithmetic and for every amplitude at which the flow is defined. They do not determine whether a clock crossing will be early or late. Direct nonlinear interactions at order B²C are still possible.

## Delay estimate

The weak canonical equation has a leading nonlinear source −a[Q LQ+L(Q²)/2]. The integrated second term vanishes. For an approximately harmonic source packet the carrier-cycle average of ΣQ LQ is the leading energy. Averaging over the five labels gives a negative effective long-wave source of integrated strength −aE for the neutral branch. With speed one, a spatially compact, stationary point approximation predicts a local potential −aE/(4πd) after the wave arrives. A slow clock near rest is expected to have fractional rate shift aQ, so an upward crossing that occurs at time t without the source is expected to be delayed by

    δt ≈ a² E max(t−d,0)/(4πd).

Only the positive separations d=|w| enter this formula. The preparation, finite width, lattice dispersion, source motion and probe diffraction all affect accuracy. It is a timing estimate. No force or separate scalar potential is inserted in the dynamics. The system has no strict front at unit speed.

## Integration, calibration and readout

The primary step is a kick in P of duration h/2, drift at fixed P for h, then a second kick h/2. Successive kicks at the same q are merged. For the drift we integrate q̇=c(q)P by classical fourth-order Runge–Kutta. In the higher-order check we compose steps of lengths αh,(1−2α)h,αh with α=1/(2−2^(1/3)). This is a symmetric sequence of lengths. The approximate drift keeps fourth-order accuracy but does not imply exact symplecticity. For speed, the velocity factor is evaluated with its degree-nine Taylor polynomial at zero. The exact library-function repeat checks this approximation. We save initial and final energy and the maximum |q| sampled every eight steps and at the end.

At each time step retain the five q values at the probe location, the center of the source and the opposite location. Choose the pair z,−z from the positive maximum of the initial probe velocity at x=y=0. Count upward crossings of the difference after launch, and pair by index with crossings of the same probe launched alone. Initial scores use linear interpolation. Follow-ups use fifth-degree interpolation on six neighboring samples with root bisection in the original crossing interval. The timing windows depend only on source-off times. We record through 49 for the main runs and 65 for the distance check, allowing delayed crossings past the measurement cutoff. Comparisons across runs measure reproducible numerical shifts. They do not constitute an internal synchronization protocol.

## Files and replay

Run `sh replay.sh scores` on a cloudml CPU to verify archives and recompute scores. Use `sh replay.sh` in a copy to rerun every trajectory with Python 3, NumPy and g++. It uses at most ten concurrent single-thread simulation processes in the replay. Each .npz contains trace (rows of 15 values as above), info (initial energy per label, source energy per label, final energy per label, peak sampled |q|), the two carrier arrays and a JSON configuration. Every result is reproducible from these small detector records. There is no need to store full spatial histories.

* run.py and scores.log cover the x-even source and primary controls. Each line gives key, label index, crossing counts, relative final energy error, maximum absolute early timing shift, late minimum and maximum delay, median delay over the a=1 estimate, and peak detector signal. results.json preserves event times, shifts and predictions.
* extend.py and follow.json add opposite polarities and time convergence. The rows give calibrated time, two individual shifts, half-sum, half-difference, point estimate and an auxiliary integrated label-mean from the original main source-only run. The last column uses that same reference for every row. Its absolute value is specific to the main source. The timing test uses no source-only subtraction.
* symmetric.py and symmetry.json cover the x-odd source. Arrays give times, shifts and predictions (use only post-front predictions). symcheck.log lists number of late crossings, relative terminal energy discrepancy, peak sampled |q|, largest absolute early delay, smallest and largest late delays, minimum, median and maximum ratios. Z1, Z10, Z50 add even carrier components at 1%, 10%, 50% amplitude relative to the odd component, followed by normalization. ZT and ZTfine use the higher-order sequence.
* distance_score.log and refine_score.log give distance, count, minimum and maximum delay, median delay per elapsed retarded time and median, minimum and maximum ratios to the point estimate. Each final line fits a slope to the three logarithms of the medians against log distance.

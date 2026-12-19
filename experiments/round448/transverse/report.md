# R448 — Two transverse instabilities of revised-rule matter

All results here concern **rev**, d=3, classical, no pin in the evolution, with the asymptotic vacuum fixed at unity. The original mod-five potential does not preserve the rotating solution. No lifetime under orig follows.

## Results

The y instability closes near J=94.40 by a **zero-frequency stiffness crossing**. A second instability in the untwisted w direction opens and closes inside this same interval. A simulation suppressing w is blind to it. At ω=.34 it is slightly faster than the y instability (0.04770 against R412's 0.04606 at h=.5). Thus the previous approximate outer stability window survives while the number and character of unstable disturbances change.

| R | h | y entry J | w entry J | w exit J | y exit J |
|---|---|---:|---:|---:|---:|
|90|.5|51.73788|56.19245|87.37316|94.20797|
|150|.5|51.73788|56.19245|87.37316|94.20797|
|90|.25|51.81120|56.28932|87.51936|94.35141|
|90|.125|51.82953|56.31353|87.55590|94.38725|
|second-order extrapolation||51.836|56.322|87.568|94.399|

The shift decreases by about four on each halving. The largest J change with radius at h=.5 is below 3×10⁻⁸. The finest-grid crossing frequencies in order of increasing J are .36756056, .35502678, .30593074, .29918677. These are radial finite-volume calculations. The extrapolations assume second-order errors and do not bound effects of a Cartesian mesh.

## Mechanism and signatures

Use R412's radial branch and rotating operator. For the perturbation x in volume-normalized coordinates the equation is x''+Cx'+Kx=0, C skew-Hermitian and K Hermitian. With y momentum j and w momentum k the extra stiffness relative to the y-only problem is

    (2−2cos(2πk/5))/8 × [diag(X²)+T diag(X²) T]/2 .

This positive form can leave a negative direction in j=0 because the fixed-total-charge rank-one stabilizer acts only on the uniform j=k=0 monopole. No such stabilizer applies to the w modulation. The background is T-even, so parity separates. The conjugate momenta give conjugate blocks.

Block Gaussian elimination counts stiffness negatives via the inertia of successive radial Schur complements. In audit.txt and audit2.txt the last two numbers are negative counts for ℓ=0 and 1. Of 51 frequencies .270 to .395 in steps .0025 at R=90,h=.5, 28 have a single negative in y=1,w=0 and 20 have a single negative in y=0,w=1. Both are T-even, ℓ=0. All other tested transverse blocks have zero negatives, including mixed blocks and T-odd. The untested T-odd k=2 follows by monotonicity in the added form, as do ℓ>1 from ℓ=1. The homogeneous T-even sector is outside this audit. This sampling cannot exclude narrow extra windows between points.

For an eigenvector (q,v) of the first-order generator the quadratic energy is q* K q + v* v. On the stable side of both y crossings the imaginary pair has positive Krein signature (energy divided by the sum of absolute terms =1). The w block likewise has positive stiffness there on its own stable side. On the unstable side the pair is real with cancelling energy terms. At the upper y crossing on the finest mesh the growing rate is .00381052 at ω=.29938677 and the oscillatory frequency is .00380881 at .29898677. Residual norms are below 5×10⁻¹⁴ there.

One can predict this transition without fitting the growth. For unit soft stiffness eigenvector q, eigenvalue e, the measured |q* C q| is below 5×10⁻¹⁵. The hard component of a small-λ eigenvector is −λ K_perp⁻¹ C q to leading order. Projecting the equation back onto q gives

    λ² ≈ −e / [1 + (Cq)* K_perp⁻¹(Cq)] .

At h=.5 the denominator near the four edges is about 33.26, 3.705, 3.623, 5.230 in the same order. The largest relative error in predicted λ² falls from .00221 or less at |Δω|=.0002 to .000213 or less at .00002. Both signs checked at every edge. This is a soft mode changing from oscillation to exponential growth through zero. There is no evidence of a collision of opposite signatures at nonzero frequency at these edges.

## Independent evolution of the w mode

nonlinear.py integrates the original lab-frame coordinates of **rev**, with the T-even force projected after the primitive force evaluation. This is exact on the invariant T-even sector. It keeps all five w cells, five x cells and five counter values, holding y uniform. The initial displacement is a first cosine in w multiplying the charged amplitude with unchanged initial velocity. No generator eigenvector is used to seed the mode. The outer neutral w-uniform field uses the radial Robin condition, the others Dirichlet. R=90, h=.5, measured log slopes of volume-weighted w-dependent norm on t=60–140.

| ω | dt | seed | measured slope | norm at 150 / initial |
|---|---|---|---:|---:|
|.34|.05|10⁻⁶|.04766450|433.41|
|.34|.05|5×10⁻⁷|.04766450|433.41|
|.34|.025|10⁻⁶|.04766193|433.25|
|.30|.05|10⁻⁶|.00584689|.73|

The .34 prediction .04770239 agrees within 0.09%. The first and second half-slopes at dt=.05 are .047611 and .047738. The .30 control oscillates and its individual slopes differ by a factor of five. Its positive fitted slope cannot be read as an instability. These runs test early linear growth. They do not settle nonlinear saturation, fission or eventual dispersal.

## Replay

On cloudml3 in /public-tools/r448 use Python with numpy and scipy. The copied radial.py and transverse.py come from R412. Execute each command sequentially.

    sh go.sh
    sh wg.sh
    sh ng.sh
    python3 fit.py > fit.txt
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python3 audit.py 90 .5 > audit.txt
    python3 audit2.py 90 .5 > audit2.txt
    python3 soft.py 90 .5 > soft.txt

Each shell script uses four single-thread workers. out* contains y, wout* contains w, nout* contains lab-frame norm time series. soft.txt columns are j,k,root,offset,projected Coriolis magnitude,effective inertia,relative λ² error. The wscan imaginary mode chosen by largest real part can be arbitrary within floating-point error, so the near-zero pairs on the stable side are checked directly in soft.py.

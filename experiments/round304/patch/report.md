# Finite preparation and unknown gain

A single return from a repeated grating depends on how the grating was prepared. A localized version with the same carrier defeats a calibrated forecast even when the multiplication rule is unchanged. For a known envelope, three measurements at the same site can recover the classification without knowing the gain.

## Setup

There are 3,125 periodic functions f, grouped into 85 rooted classes as in R302. A positive rule gives a constant nonzero commutator around a unit square, or equivalently f(x)=ax+b with a nonzero mod 5. The launch occupies label zero, x and y multiples of five, and every w, with a product of compact cos¹² envelopes of radius R. The receiver is the value on label zero at the origin. The calculation is the infinitesimal linear response. A single unknown, possibly negative scalar multiplies all observations. Timing errors are independent for each observation within ±2 microscopic steps.

Normalize a vector of readings to unit length and compare with the normalized target up to sign. We choose observation times using the following smooth-limit calculation before scoring finite-step measurements. The detector accepts a normalized distance at most half the minimum predicted negative distance. The design uses the entire comparison family, so its success tests a transfer in resolution and measurement conditions.

## Independent calculation

With h=.2/d, the physical box has side L and N=5dL points per axis. At L=2R each envelope has only 13 Fourier coefficients, indexed −6 through 6 with weights binomial(12,6+k)/4096. The grating adds frequencies 2πj/5. Fourier transform in y,w and label z, and use a five-site cell in x. The horizontal nearest-neighbor Laplacian in a mode (kₓ,kᵧ,j,r) has diagonal

    4−2 cos(2π kᵧ/N+2π(j+r f(x))/5).

Adjacent off-diagonal entries equal −1 with the boundary phase exp(2πi·5kₓ/N) across a cell. Weight each eigenvalue λ by the squared first eigenvector component and average over the five carrier values j and label frequencies r. The whole force eigenvalue is

    B=K[λ+4 sin²(πkᵥ/N)]+4H Σᵢ sin²(5πkᵢ/N),

where kᵥ denotes the W frequency, K=K₀/d², H=1+K₀−K. For each mode with both initial slices equal to one, propagate the scalar recurrence uₙ₊₁=(aₙ−.04B)uₙ−uₙ₋₁. The coefficients have period four, with the first and fourth equal and the middle two equal. The four-step matrix has determinant one and trace u₄+u₃ by this symmetry. Taking its power gives the two consecutive values at the scheduled time. Neighboring readings follow by two backward or forward steps.

In the smooth calculation the X boundary phase tends to one and the corresponding y envelope frequency tends to zero. The return of this mode tends to

    cos(t √[α(K₀λ+(1+K₀) |2πk/L|²)]),   α≈1.00000926927.

Thus even an ideal gain-invariant detector sees a mixture of carrier oscillations with spatial frequencies set by the preparation. Increasing resolution preserves this dependence.

## Results

Every decoder chosen using the spatially repeated grating rejects the positive class on each finite envelope R=20,40,80. For R=40 the new three-time forecast gives readings .04598478, −.00860139 and −.03611976 at times 20,28,32 with acceptance radius .287319. At d=16 and 64 all 3,125 rules are classified correctly over every allowed timing skew. The minimum margins are .1930 and .2602. Before the unknown gain, an additive error strictly below .00326 times the launch amplitude on each reading suffices at both refinements. This conservative bound uses the change in normalized direction ≤2||error||/||signal||. At d=4 exact timing passes while allowed timing error can reject the positive class. With two readings the d=16 detector can accept 20 false positives under timing skew. The four-time version also passes at d=16 and 64.

The R=40 design rejects the positive class at both R=20 and R=80, including in the smooth calculation. Preparation mismatch is sufficient to explain this failure. The maximum absolute finite-step error over all eight times and all representatives at R=40 falls from .01223 to .00307 to .000769 for d=4,16,64.

A direct 80³×5 simulation of three rules with d=1,R=8 at time 4 and four neighboring ticks agrees within 8×10⁻¹⁶. The uniform-envelope limit agrees with the R302 reference within 2.1×10⁻¹⁵ for three rules. We padded five selected cases to twice the side with frequencies through index 32 per axis and checked the smooth limit and d=16. Maximum observed changes are 1.35×10⁻¹¹ at R=40 and 7.8×10⁻¹² at R=80. At R=20 they reach .00668, so some of the smallest-box measurements include image effects. The padded estimates include spectral truncation and roundoff.

Run sh replay.sh for scoring from the archived arrays. Run FULL=1 sh replay.sh for optional regeneration with NumPy, which is compared by tolerance. The experiment assumes periodic grating sites, known clock phase apart from bounded error, and no nonlinear signal. Label multiplication remains limited to residues mod 5.

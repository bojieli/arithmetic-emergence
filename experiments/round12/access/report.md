# How much access to the internal coordinate does an observer need?

With the equation, clock and launch center known, an observer could infer periods 10 through 16 with at least 92.5% accuracy in each of five equal-energy launch tests. The observer was given neither gain nor launch width. A uniform launch gave exact chance performance. The detector still reads one internal residue, so these tests assume more access than an observer who can only average over the internal coordinate.

## Preparation and observable

Keep the six-neighbor graph and the equation $i\dot\psi=L\psi+(|\psi|^2-1)\psi$ around unit background. At one base point excite a real perturbation at an odd number m of consecutive residues centered at zero. Use m = 1, 3, 5, 7 or 9. With contrast a, the initial perturbation is 1 on that block and $1-a$ elsewhere in the same fiber. All other base points have zero perturbation. The choices are a = 1, 0.5, 0.25, 0.1 and 0. At a = 0 the width has no physical meaning.

Let $r_{p,m}$ be the time trace at the center of the block for full contrast. Linearization gives the real response operator $\cos(t\sqrt{L(L+2)})$. A uniform perturbation stays in the neutral sector and yields a trace b independent of p. The detector output is
$$
y=g[b+a(r_{p,m}-b)]+\epsilon .
$$
Here g is uniform on [0.7,1.3] and independent measurement errors at each time are Gaussian with standard deviation 0.01. Readings are taken every eighth of a time unit through 12, for 96 samples. This is a linear response calculation in normalized units with errors added after the gain. The gain and exact contrast are hidden.

## Estimator

Project orthogonally to b, removing any unknown uniform component. For each candidate period and width, project its full-contrast template and normalize the projected vector to unit norm. Select the template with largest projection onto the observed record. This minimizes the residual after fitting a free neutral coefficient and a nonnegative signal coefficient. If every score is nonpositive, the fitted signal is zero and the first candidate wins the tie. The model allows a broader range of amplitudes than actually used in generating records. A comparator selects among the seven periods with known width.

For each width, draw 1,000 independent pairs of noise vector and gain. Use each pair once per true period and contrast for paired comparisons. All 7,000 decisions per condition therefore share randomness within blocks of seven. The output stores integer hit counts. This Gaussian simulation computes scores directly using linearity of projection. At a = 0 each noise draw yields the same decision for all seven truths and therefore exactly one correct period. The same chance limit would hold for any decoder on fresh data with uniform priors.

## Equal launch energy

At full contrast and fixed peak amplitude, a width-three launch gives 99.94% correct compared with 97.27% for width one. However, the quadratic energy of a real kick u is $\langle u,(L+2)u\rangle$. No two excited vertices at a common base point are graph neighbors. Hence the energy is $8\sum_z |u_z|^2$ and a width-three launch uses triple the energy. A second run scales all full-contrast amplitudes by $1/\sqrt m$ with the same noise and gain. At equal energy, accuracies for widths 1, 3, 5, 7 and 9 are respectively 97.27%, 97.23%, 92.76%, 92.77% and 92.51%. These small differences do not identify a unique best preparation.

For width one at fixed peak, decreasing contrast from 1 to 0.5, 0.25, 0.1 and zero reduces accuracy from 97.27% to 75.57%, 43.64%, 21.01% and 14.29%. Total energy actually increases as the uniform component fills the fiber. It is variation across internal residues that distinguishes the periods in this experiment. A detector averaging over the entire fiber would eliminate every nonconstant harmonic in the linearized model. Its neutral signal would retain only an overall scale depending on preparation, confounded here with unknown gain.

## Numerical checks

As in the local return study, use XY adjacency B divided by four and midpoint W momentum w so that $L=6-4B-2\cos w$. Symmetry of B means that moments from a block to its center equal moments from the center summed over the block. Evolve the Chebyshev recurrence on the exact support of $T_j(B)\delta_o$ to degree 127, taking those sums at zero base displacement. Cosine interpolation at 128 nodes integrates against these moments, followed by equal-weight quadrature over 128 W angles. The maximum change from 96 to 128 nodes on both axes was below $9\times10^{-14}$. Width-one traces agreed within $1.7\times10^{-13}$ with the earlier degree-255 computation using squared norms of lower-degree Chebyshev vectors. The inference uses identical forward and fitted models. Timing drift, geometry mismatch, varying detector position and nonlinear signal amplitudes remain untested.

Run python3 run.py with a C++17 compiler. The code and generated results are self-contained.

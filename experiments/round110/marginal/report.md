# A condition on total link weight, not the number of axes

The original three-dimensional carrier was tuned to admit a neutral mode of nearly zero frequency. Repeating the exact same link weight along each axis reproduces this condition only in three dimensions among the tested cases. Dividing a fixed total weight equally among all directions reproduces it in **all five** dimensions from two to six. These are two distinct continuation rules.

## Exact orbit

Let W denote the sum of axis weights and κ the ratio of one-step to five-step links. Every active axis has an even period. The spatial pattern alternating at every link has Laplacian eigenvalue C = 4W(1+κ). Use time step h and local force f(u) = u(0.2 log|u|−1). All tested carrier values lie above the logarithm floor. When all counter copies agree, both the arithmetic twist and the added coupling vanish from the dynamics. This is why this comparison holds for both R107 and its predecessor.

Set the previous and current amplitudes to A. Requiring the next three to be B, −B, −A closes the eight-tick orbit by sign symmetry. Write r=B/A. Substitution gives

    r + 2 − 1/r + h² log(r)/5 = 0
    log A = 5[1 + C + (r−1)/h²].

The first expression increases strictly from negative to positive on (0,1). For h=.2 its root is .41524542946407314. A change of dimension at fixed axis weights changes the required amplitude exponentially. From three to four the factor is approximately 3.17 × 10¹⁰. The comparison follows that particular family of exact orbits. It does not claim that random initial data find those orbits or rule out other families.

## Neutral threshold

For a perturbation of spatial eigenvalue λ, the four single-tick recurrence coefficients are 1+a,1+b,1+b,1+a with

    a = r + h²(C + .2 − λ)
    b = a + h² log(r)/5.

A positive four-tick sequence proportional to (1,a,a,1) solves the recurrence when ab = 1. The positive root gives C−λ=C* ≈ 14.506907304604198 at h=.2. Because the product increases there, varying total weight crosses a unique threshold for this positive branch. Equivalently the four-step trace is +2 there. Our decimal κ=.20890894205034952 puts the zero mode on the stable side by 4.21 × 10⁻¹⁵ in C. Reinstating exact criticality would require κ=.2089089420503498708… in three equal unit directions. The residual nominal gap is about 6.49 × 10⁻⁸ in frequency units.

The threshold concerns this neutral mode and this orbit. It does not imply stability of the full spectrum. In particular it does not eliminate the [biased neutral instability](../../round107/stability/report.md).

## Numerical checks

With W=d the spatially uniform four-step traces are −.403057, almost 2, 5.902402, 11.668308 and 19.695473 in d=2 through 6. In two dimensions the branch has a finite frequency. In dimensions four through six it grows exponentially. An extra even cycle of only two sites still supports the alternating pattern and contributes its full weight. Identifying that direction with a single locked site removes its Laplacian altogether. An extra axis of weight 10⁻⁷ already predicts a uniform growth rate .0006954. The short-cycle and locked controls use these exact reductions and do not count as independent lattice acquisitions.

With W=3 in every dimension the four-step trace is identical. At axial wavelength 6,400 sites the phase speeds in units of one spatial step .2 per tick .2 were 1.22986, 1.00417, .86964, .77783 and .71006. The speed scales as √(3/d) to leading order. For the calibrated sequence, frequency scales as inverse wavelength until the tiny detuning becomes relevant. Changing h from .2 to .18 or .22 changes the required total weight from approximately 3 to 3.71039 or 2.47439.

A separate nonlinear calculation evolves both transverse parities at every axial site with the actual logarithmic force. This is an invariant subspace of the full graph. It uses opposite relative disturbances of 10⁻⁵ on each of the two initial slices and projects after four ticks. The maximum absolute trace error against the transfer calculation was 5.1 × 10⁻¹⁰. This accuracy cannot resolve the decimal detuning. The [plan](protocol.md) distinguishes the initial discovery from the controls.

Run python3 run.py. In results.json rate denotes oscillation frequency on the stable branch or growth per unit time when unstable. The speed field is the phase speed of that axial harmonic. In a gapped system it need not be a signal speed. The first three fixed-weight traces were seen before the plan was recorded.

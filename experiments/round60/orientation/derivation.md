# What protects the phase against cancellation?

Let Dᵢ denote the measured complex coefficient in each detector pixel. The five phase settings, subtraction of the solo response and extraction of the first harmonic are unchanged. The old detector uses (ΣDᵢ)². Two equally strong pixels with opposite signs give zero even if each carries exactly the right phase up to sign. The local squaring rule instead uses

    Q = Σ Dᵢ².

If Dᵢ = e^(iφ) Aᵢ for real Aᵢ, then Q = e^(2iφ) Σ Aᵢ². Arbitrary spatial changes of sign disappear. More generally the rule is invariant under every real orthogonal change of pixel basis, including permutations, because Q = Dᵀ D. This explains why no heading is needed by this receiver once the disk is located. It does not imply the dynamics preserve the phase under every change of flight direction.

## Necessary and sufficient condition on an observed field

For analysis only, set φ = 2πab/5 and write w = e^(−iφ)D = A + iB with A and B real vectors. The rotated doubled phase is the argument of

    e^(−2iφ) Q = ||A||² − ||B||² + 2i A·B.

The doubled-phase decision has a half-width θ = π/5. Away from ties, the phase is correct precisely when

    tan θ (||A||² − ||B||²) > 2 |A·B|.

The instrument additionally requires |Q| > 10⁻²⁴. By Cauchy–Schwarz, ||B||/||A|| < tan(θ/2) suffices for phase correctness. It can be conservative when A and B are almost orthogonal. The decoder itself never uses a or b.

## Exact distance to a wrong-angle boundary

This secondary analysis followed inspection of X results. Let E = ||D||². In real coordinates v = (A,B), each of the two oriented boundaries has equation vᵀ M v = 0. The two symmetric matrices are

    M = [ sin θ I    ±cos θ I ]
        [ ±cos θ I   −sin θ I ].

The correct sector requires both forms to be positive. Each M squares to the identity. Write v as the sum of its orthogonal projections p and n onto the +1 and −1 eigenspaces. The form equals ||p||² − ||n||². To reach its zero set one must make the projected lengths equal. The shortest perturbation leaves the two projected directions fixed and changes both lengths to their mean. The resulting relative Euclidean distance to the boundary is

    r = (||p|| − ||n||) / √(2E).

Take the smaller r of the two boundaries. Equivalently, with s the smaller of the two forms divided by E, r = √((1 − √(1 − s²))/2). A wrong sector cannot be reached with a smaller perturbation. At the boundary a tie convention can matter.

A tiny resultant triggers rejection even at a correct angle. For any perturbed vector whose squared sum has magnitude at most τ, either quadratic form has absolute value at most τ. Its absolute distance to a zero set is therefore at most √(τ/2), since the squared difference of two nonnegative lengths is at most the absolute difference of their squares. Subtract √(τ/(2E)) from r for a conservative guarantee covering that rejection rule, with τ = 10⁻²⁴.

The program distance.py builds a closest perturbation explicitly in pixel space. For correctly decoded samples it checks the relative norm, the zero of the active form, and opposite signs at scales 0.99999 and 1.00001 of the perturbation. The simpler bound in certificate.py uses |ΔQ| ≤ 2 ||D|| ||ΔD|| + ||ΔD||² and reports √(1+s)−1. Both are statements about errors in the final measured complex vector. Neither controls perturbations of the simulated wave, center tracking, timing or the preceding field dynamics.

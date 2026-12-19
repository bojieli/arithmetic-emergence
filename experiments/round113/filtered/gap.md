# A uniform lower bound for the site-saturated charged gradient energy

For these periodic dimensions the charged spectrum of L lies inside [ℓ,C−ℓ], ℓ greater than .215918257142067. This statement applies to L on Q only. Neutral constants have eigenvalue zero.

Take a nonzero Fourier character r of the counter and diagonalize shifts by five in x and unit shifts in y. The unit x,y adjacency becomes a five-site Hermitian operator

    (A v)ⱼ = e^(iX) vⱼ₊₁ + e^(−iX) vⱼ₋₁ + 2 cos(Y+2πrj/5) vⱼ

on cyclic j. Its characteristic determinant is

    z⁵−10z³+(15−10 cos(2πr/5))z−2 cos(5X)−2 cos(5Y).

[gap.py](gap.py) verifies the formula by exact permutation expansion over the fifth cyclotomic integers at r=1,2. The other characters follow by reflection. For z>√6 the polynomial increases, and its smallest value at fixed z occurs when r=±1 and both cosines of the quasi-momenta equal one. The largest root there falls between 2.96644798914337 and 2.96644798914338 by rational brackets with the radical isolated. Hence κ(4I−A) is bounded below by ℓ=κ(4−2.96644798914338). All remaining Laplacians are nonnegative. At X=Y=0 with zero axial momentum their contributions vanish. All links change parity, so multiplying by (−1)^(x+y+w) preserves Q and interchanges L with C−L. This gives the upper bound. The proof requires the indicated periodic parity, twist and periods divisible by five.

Write D=⟨w,Lw⟩ for a nonzero charged field. The spectral interval implies

    ‖Lw‖² + ℓ(C−ℓ)‖w‖² ≤ C D.

Applying the arithmetic-geometric mean inequality gives ‖w‖ ‖Lw‖ ≤ 4.12923 D. For |b(S)|≤1, the interaction obeys |⟨bw,Lw⟩| ≤ 4.12923 D even for nonuniform S. Thus at |γ|=.001 the charged spatial potential ½D−γ⟨bw,Lw⟩ is at least **.99174154 times** its uncoupled value for all w,S. This is a bound on an energy at fixed field. It gives no sign guarantee for the derivative with respect to a neutral shift, no lower bound for the log onsite energy, and no dynamical confinement guarantee. R114 supplies an explicit sign reversal of that derivative.

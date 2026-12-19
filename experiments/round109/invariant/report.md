# A total loses the sign of the product permanently

In the [coupled model](../../round107/arithmetic/report.md), let \(p=qab\bmod 5\). The full first spatial harmonic reads \(p\) after the first update when measured at a known axial origin. Spatial totals behave differently. Both the total added neutral source and the total scalar field acquire a nonadditive contribution at state 2. With calibration and sufficient precision either can distinguish \(0,\{1,4\},\{2,3\}\). Neither can distinguish the two signs within each pair, even with unlimited time and precision.

## Which total and which time?

The two launched cosines have axial and counter indices \((4,1),(3,2)\) on rings of lengths \(5L,5\). The launch on the checker is state 0. The first wave occupies \(x=a\pmod5,y=12\) and the second occupies all \(x\) at \(y=12+d\), with \(d=10,6,2,-2,-6\) for \(b=0,1,2,3,4\). Set \(P\) to counter averaging, \(v=(I-P)u\), \(S=(I-\mathcal L/C)Pu\), where \(\mathcal L\) is the positive graph Laplacian and \(C=12(1+K)\). The added potential is \(-\gamma\sum Sv\mathcal Lv\). We evolve the full negative gradient including both charged terms.

Write \(\langle\cdot\rangle\) for the transverse sum on the 100 by 100 grid and mean over axial and counter indices. The quantities measured are

\[
J_t=\gamma h^2\langle v_t\mathcal L v_t\rangle,\qquad U_t=\langle u_t\rangle,\qquad
\Delta X=X_{AB}-X_A-X_B+X_{\emptyset}.
\]

\(J_t\) enters **state t+1** and assumes access to the force decomposition. \(U_t\) requires just the simultaneous field measurements. The pure checker has zero total. Summing the field update gives \(U_{t+1}=2U_t-U_{t-1}+h^2\langle f(u_t)\rangle+J_t\). Thus \(\Delta U_2\) can appear even though \(\Delta J_1=0\).

## Independent check and delayed response

The independent C++ implementation accumulates positive squared edge differences for J. It computes the harmonic separately from local \(v\mathcal Lv\) with the neutral filter applied in Fourier space. It uses the exact translation quotient of the launch, retaining ten x sites, all 100 y sites, and \(j=w-Lz\pmod{5L}\). A separate sparse Decimal implementation checks states 0 through 2 for L=12.

Across the [R108](../../round108/charge/report.md) sweep, the known-origin harmonic classified 400/400 active cases. All 176 omission controls were silent at threshold \(10^{-10}\). The weakest active amplitude was \(4.81\times10^{-10}\), the largest control \(8.80\times10^{-16}\). The maximum relative residual of J additivity through state 1 was \(1.81\times10^{-16}\). The spectral cancellation proved there holds exactly. \(U_0,U_1\) are additive by disjoint support and the summed equation.

For \(e=10,\gamma=.001,h^2=.04\) across all 16 geometries with \(a=0,b=0,1,2\), \(\Delta J_2\) ranged from \(6.84\times10^{-10}\) to \(8.02\times10^{-8}\), including nonzero responses at zero twist. **Nonadditivity alone does not identify multiplication.** At \(L=12,q=1,b=2,a=0\), \(\Delta J_2=2.93036505\times10^{-9}\) and \(\Delta U_2=-6.69023828\times10^{-11}\). Changing just a to 1 changed J by \(8.93\times10^{-18}\) on a baseline of 5.56 and U by \(2.15\times10^{-20}\) on a baseline of 5.87. These changes are below binary64 precision. Decimal runs at 100 and 130 digits agreed to absolute error below \(7\times10^{-97}\) for the checked totals. Repeated precision provides numerical evidence, not an interval proof.

## Symmetry and equal energy

The map \((x,y,w,z)\mapsto(-x,y,-w,-z)\) preserves the graph, checker and B wave while taking a to −a. Reflecting y about 12 with the same w,z inversion takes nonzero b to −b. Reversing only w,z exchanges twists q and −q. Every spatial total invariant under these relabelings therefore gives identical histories for opposite product signs. Under a uniform prior on the 25 launches at fixed nonzero q, the maximum signed success is \((9+8)/25=68\%\). This applies jointly to both totals.

An even x translation n with shear \(z\mapsto z+qn(y-12)\) is a graph automorphism preserving the checker. Taking n congruent to a modulo five maps the zero-column launch to column a with B phase \(-2qad\,2\pi/5\). Thus the fixed-b response can depend on a only through a relative phase. This also shows that an unknown independent B phase destroys identifiability from totals if arbitrary phase changes are admitted. When \(b=0\), all a are equivalent.

At fixed L and q all 25 initial excess energies agree. The kinetic and local terms are sums of identical translated inputs. The checker graph cross term vanishes on counter averaging. No edge links A directly to B. Each input's graph energy is invariant under its own translation, and S vanishes initially. The code checks kinetic energy from the initial two-slice difference plus current potential, relative to the checker. It found zero spread. This is an initial equality only, without a claim of exact discrete energy conservation.

## Why the product contrast is so small

The [protocol](protocol.md) predicted a degree-four mixed response and a degree-seven contrast in U. Its predicted degree-fourteen contrast in J was **wrong**. Translating x by five and negating the field also changes the sign of γ. At fixed nonzero γ the required evenness fails.

For small e the first two updates are analytic around the nonzero checker. Axial translation accompanied by an x shift of five preserves that checker and launch supports. Counter translation also preserves them. Net carrier orders r,s in an integrated Taylor term must satisfy \(4r+3s=0\pmod{5L}\) and \(r+2s=0\pmod5\). Below degree 15 for L at least 12 there is no nonzero axial alias. The lowest phase-sensitive possibility is \((3,-4)\) or its conjugate. For the chosen B offset its real dependence is proportional to \(\cos(4\pi p/5)\). Phase-independent mixed terms can start at degree four.

In \(J_2/(\gamma h^2)\) the degree-seven term is absent. For γ=0 evolution its quadratic observable is even in launch amplitude by field negation and the five-site translation. Every γ-dependent term in the charged field through state 2 contains a neutral subproduct from state 1. The first injection uses a single carrier and its conjugate because the rows are disjoint and unlinked. Other neutral factors come from the projection of the separate on-site launch responses. A neutral single-carrier subproduct needs an opposite-sign pair or at least five factors of one carrier. Neither can fit in exactly three A factors and four conjugate B factors. Degree eight has the wrong parity of net orders. This gives a lower bound of nine at this time only.

In Decimal runs at \(e=.01,.02,.04\), the \(a=1\) versus 0 contrast at both b=1 and 2 grew by factors close to 512 in J and 128 in U per doubling, consistent with degrees nine and seven. At b=2 the mixed response of each grew by about 16. The additional small amplitudes were chosen after inspecting the first run.

## Calibrated classification

For each observable, take the minimum over pairs of distinct product magnitudes of the maximum absolute difference over measured times. Average over exact symmetry copies first. A gap greater than twice the absolute noise bound separates labels under nearest-template classification. We also subtract a numerical allowance using the largest spread among symmetry copies. This is an empirical check on numerical error.

At L=12, q=1, e=10, without b side information, the history through state 48 gave minimum gaps \(7.33\times10^{-11}\) in J and \(2.64\times10^{-6}\) in U. A \(10^{-12}\) absolute error budget first separated magnitudes by state 8 in J and 6 in U. At \(10^{-6}\), U separated at state 37 and J never separated through 48. At L=24, U first reached the latter criterion at 48. Reducing e to 2.5 at L=12 reduced the history gaps to \(3.89\times10^{-16}\) and \(1.23\times10^{-10}\). Reversing e alone changed the gaps slightly. Reversing both e and γ negated both histories within numerical precision.

As a separate transfer check, take one template at q=1 for each of the seven distinct \((|b|_5,|p|_5)\) combinations. Test all 25 q=−1 launches using only the nearest scalar template. J at state 8 and U at state 37 each recovered 25/25 magnitudes. The smallest wrong-class distance minus correct-class distance was \(2.16\times10^{-12}\) and \(2.004\times10^{-6}\), respectively. The twist reversal is symmetry-related and the times were chosen from the sweep. This tests the implementation under calibration, without establishing generalization to other launch families. These time series extend beyond possible periodic returns. They provide no evidence for a gravitational mass measurement.

Run `sh replay.sh` here for regeneration and local hashes. `records.json` stores [L,q,last state,e,γ] and rows [a,b,state,J,U,initial energy excess,real and imaginary harmonic at state 1]. A negative label omits its input. In `wide.json` and `tiny.json` the first quantity per state is the unscaled Dirichlet form, so the analysis multiplies by .00004 for the primary law. Compiler and libm differences can change last digits.

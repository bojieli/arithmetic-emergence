# A positive two-edge source preserves the tested products

The same detector read all 300 primary products at state 2. All 132 missing-input controls stayed silent through that state. The change extends the maximum reach of one update from two original edges to three. At launch, counter averaging prevents the longer links from transmitting a joint arithmetic signal early.

## Which energy changed?

Use the [R107 checker and graph](../../round107/arithmetic/report.md) and the [R114 saturated energy](../../round114/edges/report.md). Denote counter averaging by P, the positive spatial Laplacian by L and its link weights by \(c_{ij}\). Write \(K=.20890894205034952\), \(C=12(1+K)\), \(\tau=.04\), \(\rho=\tau/12\), \(a=\rho C\approx .04836\). Only the bond density uses the new Laplacian D.

\[
Q=I-2L/C,\qquad L_2=\tfrac C4(I-Q^2)=L-L^2/C,\qquad
D=(1-a)L+aL_2=L-\rho L^2.
\]

Each site has weighted degree C/2. Q is therefore symmetric stochastic. Two independent successive choices of an outgoing step give \(Q^2\). For distinct sites the D weight is

\[
d_{ij}=(1-a)c_{ij}+\frac aC\sum_k c_{ik}c_{kj}.
\]

Every ordered path contributes, including paths whose order changes the counter endpoint. A return to the starting site contributes zero squared difference. All weights are nonnegative. The bare evolution retains L, as does \(T=I-L/C\). Write \(v=(I-P)u\), \(S=TPu\), \(B=b(S)=S/\sqrt{1+S^2}\). With pointwise products, the added potential and force are

\[
M_i=\tfrac12\sum_jd_{ij}(v_i-v_j)^2
 =v_i(Dv)_i-\tfrac12[D(v^2)]_i,\qquad
\Delta V=-\gamma\sum_i B_iM_i,
\]
\[
-\nabla\Delta V=\gamma\{T[b'(S)PM]+B\,Dv+D(Bv)-v\,DB\}.
\]

Varying S gives the first term. Each endpoint variation of v gives the sum of the two endpoint B values times the link difference. The last three terms already have zero counter mean because D commutes with P and B is counter-independent. The neutral source sums to \(\gamma\sum b'(S_i)M_i\), nonnegative at positive γ. Strict positivity requires a charged difference on some link. At zero twist disconnected counter sheets permit nonzero v constant on each sheet with zero source.

Since \(0\le L\le CI\), the quadratic forms satisfy \((1-a)L\le D\le L\). Hence \(|\Delta V|\le |\gamma|\langle v,Lv\rangle\). The spatial charged energy including the bare term stays between .998 and 1.002 times its uncoupled value at γ=.001. This is a global bound. Individual longer links in the combined energy may have negative coefficients because only the added term uses D. Neither the on-site potential nor long-time integration stability follows from this bound.

## Range and numerical verification

M reaches two edges, and T reaches a third. In the charged force each far endpoint can itself use one edge to compute S. Thus the maximum visible range is three original edges plus local counter averaging. A unit charged cosine at y=0, x=0 has counter mean square 1/2. The two successive +5 steps to y=10 have weight ρ, so \(PM_{10}=\rho/4\). One more +5 step in T produces \(\tau\gamma\rho/(4C)=2.29775600226\times10^{-9}\) at y=15. The measured displacement agreed within \(5\times10^{-25}\), and every y at periodic distance above 15 was silent. This is a nonlinear effect. The linearization about the pure checker has v=S=0 and the bare stencil remains unchanged.

The arithmetic solver evaluates D by repeated L application. An independent potential check enumerated the 12 single steps and all 144 ordered pairs at every site, on random fields at twists −2, 0 and 1. The maximum local density discrepancy was below \(10^{-13}\). At a central-difference step of \(10^{-5}\), the maximum relative discrepancy between direct potential derivative and negative force contraction was below \(1.02\times10^{-10}\) over nine neutral, charged and mixed directions. The direct check uses the same adjacency and counter quotient as the solver.

## Why the earliest readout survives

The two inputs have carrier indices (4,1) and (3,2) on the axial and counter rings. At launch the checker has S=0 and the input is purely charged. Only the neutral source survives. A two-edge bond can contain both inputs, even though the original one-edge stencil could not. Their cross term has nonzero counter frequency \(\pm1\pm2\bmod5\) for every path, so P eliminates it. The whole first-update perturbation is additive. Each separate input has a transverse-summed profile with period N/4 or N/3 on the observed N samples by axial translation and counter relabeling, with a five-site x shift if needed to preserve checker parity. Neither can enter bins 1 or 2. Thus no state-0 or state-1 event is possible for this preparation.

The receiver sums the counter mean over the transverse 100 by 100 grid and computes \(Z_j=(2/N)\sum_w U_w e^{-2\pi ijw/N}\) for j=1,2. At the first state when both exceed \(10^{-10}\) in magnitude it returns three times the nearest fifth-turn of \(\arg(-Z_1^2\overline{Z_2})\) modulo five. The target is \(qab\bmod5\) for launch labels a,b. This requires a global profile, known period and orientation and aligned carrier phases. The time to gather the profile is excluded.

For N=12,24,36,60, q=1,−1,0 and amplitude 10 at γ=.001, all 49,500 active and 21,780 omission windows passed. These are cyclic readings of the 432 primary records. At N=48,72 with q=±2 a further 100/100 products and 44/44 omissions passed. In the combined sweep the weakest active harmonic exceeded \(8.68\times10^{-9}\), the largest early or omitted harmonic stayed below \(1.41\times10^{-14}\), and the worst angle error was .151 rad against a half-sector of π/5. Errors bounded by \(4\times10^{-11}\) per **summed profile sample** perturb each coefficient by at most \(8\times10^{-11}\). This preserves the threshold outcomes and adds at most \(3\arcsin(8/868)<.028\) rad of angle error for these data. This bound does not cover errors introduced during the evolution.

The first harmonic of the explicit added acceleration alone, measured at a known origin, also decoded all 400 active products. Controls in the N=24, q=1 sweep limit the broader claim. At positive amplitudes .25, 2.5, 20, 40 and 60 the original two-bin detector scored 0, 25, 25, 25 and 21 of 25. All .25 launches stayed below threshold. Reversing the amplitude to −10 gave 0/25. At amplitude 10, γ=0 or −.001 gave 25/25. The scores for positive and negative γ of magnitude .005, .01 and .02 were respectively (21,25), (21,17), (13,9). The extra checks show a finite region of reliable detection with the chosen convention.

## Replay

Run `sh replay.sh`. The acquisition and checker are adapted from R107, replacing its added force in `solve.cpp`. The binary arrays contain 36 records per case, ordered by a then b from −1 through 4 with −1 indicating omission. Each record contains the three summed profiles followed by the explicit increment at state 2. The solver quotients x by a translation of ten and combines axial coordinate w and counter z as \(w-Nz\bmod5N\), an exact symmetry here. `checks.txt` lists per-twist density comparisons, the derivative sweeps and the range witness. Hashes check local reproduction. Other math libraries can differ in the final digits.

---
title: "Derivations, controls and reproduction"
---

# Research protocol and scope

These are exploratory mathematical and numerical experiments. No observational data went into the model. Parameters and comparisons were chosen to isolate mechanisms, with no preregistration. Exact identities and their numerical checks count as one line of evidence. Runs on finite quotients test identities in finite systems. The infinite-volume statements use separate arguments. Different initial velocities are explicit in each experiment. The reference clock has one tick per complete update.

**Reproduction.** From the extracted directory run `python3 verify.py` using Python 3.10+ with assertions enabled, clang++ and c++ consistent with C++17. It copies just program sources into a temporary directory, executes the 13 numerical entry points, and compares each JSON and the complete volume CSV. Integers are exact. For JSON floats the fallback relative and absolute tolerances are $10^{-10}$ and $10^{-12}$. Some random order diagnostics can depend on Python version. The saved reproduction log records results for the build machine. Checks below include independent enumeration, exact arithmetic and asymptotic arguments. They do not constitute independent peer review.

# Histories, arithmetic and metric

The presentation is $\langle X,Y,Z\mid XY=YXZ,\ XZ=ZX,\ YZ=ZY\rangle$. Count only $X,Y$ and their inverses as unit moves. Swapping neighboring letters collects each history into $Y^y X^x Z^z$. To see uniqueness take the upper triangular matrices $X=I+e_{12}, Y=I+e_{23}, Z=I+e_{13}$, with $e_{ij}$ a matrix unit. The three entries above the diagonal of the product recover $x,y,z$ in positions 12, 23 and 13. This witness follows from the presentation. Multiplying two normal forms gives

$$
(x,y,z)(a,b,c)=(x+a,y+b,z+c+xb).
$$

Thus $[X^a,Y^b]=Z^{ab}$ and $Z^aZ^b=Z^{a+b}$. The matrix check spans both operands from −20 to 20. The alternate order $X^xY^y Z^j$ uses $j=z-xy$. This change of section accounts for the coordinates used in several implementations.

## Exact counting and limiting geometry

For exactly $r$ steps, $x+y$ has parity $r$. Appending inverse pairs includes every earlier reachable state of the same parity. For each $(x,y)$ take the union of predecessor sets of heights from $(x\pm1,y)$ and $(x,y\mp1)$, adding $\pm x$ respectively to the latter two. The C++ program checks contiguity on every merge before recording just endpoints. Reversing the order of a word sends $z$ to $xy-z$. Endpoint sums are checked too. Add the last two layers to obtain the closed ball. Reducing $z$ modulo $m$ replaces each interval length by its minimum with $m$. Direct enumeration using full matrix products checks all reported quotients through radius 12.

For a closed planar projection of length at most $r$, with $p$ positive horizontal and $q$ positive vertical steps, signed area has magnitude at most $pq$ by bounding the horizontal range. A rectangle attains the bound, so the largest central height is $\lfloor\lfloor r/2\rfloor^2/4\rfloor$. Generally $|x|,|y|\le r$ and $|z|\le r^2$. Conversely for $|z|\le s^2$ write $z=as+b$ with $|a|\le s$, $|b|<s$. Use $[X^a,Y^s][X^b,Y]$ at cost at most $6s+2$. Adding $|x|,|y|\le s$ costs at most $2s$. This proves quartic growth. Even inside another finitely generated group an infinite-order commutator commuting with its two parents yields this lower bound. Bracketing a purported relation $Y^yX^xZ^z=1$ with each parent forces $x=y=0$, then $z=0$. Fixed parent costs only rescale radius. For finite central period, projection to the plane bounds volume between the planar count and $m$ times that count.

Under $\delta_h(x,y,z)=(hx,hy,h^2z)$ each word of scaled cost $hr$ is a horizontal path with $\dot z=x\dot y$ and planar length measured in the 1-norm. This gives the continuum lower bound. Conversely approximate any rectifiable planar path by axis staircases between partition points rounded to the grid. With arclength mesh of order $\sqrt h$, the excess length is $O(\sqrt h)$ and the uniform error tends to zero. Bounded variation and integration by parts give convergence of $\int x\,dy$. For lattice targets converging to the endpoint, append the vanishing planar endpoint correction first. The residual height error $\epsilon$ is a multiple of $h^2$ and the two-rectangle construction corrects it at cost $O(\sqrt{|\epsilon|}+h)$. Taking infima proves distance convergence, also for converging pairs by left invariance. The same local estimates give the usual real three-coordinate topology. The dilation determinant is $h^4$, hence metric ball volume has exponent four. See [Breuillard on growth and asymptotic shapes](https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/PolGrowth25.pdf) for background and the standard volume comparison. Smooth wave propagation uses a different horizontal norm, derived below.

## The cost of reusing arithmetic outputs

Suppose $C$ injects nonnegative integers into a finitely generated group, $C(a+b)=C(a)C(b)$, and a fixed group word $W$ with constants and $k$ total operand occurrences, inverses allowed, satisfies $W(C(a),C(b))=C(ab)$. Let $D(N)$ be the largest word length among $C(0),\ldots,C(N)$. Writing $n=Nq+r$ for $n\le N^2$ gives

$$D(N^2)\le (k+1)D(N)+K,$$

where $K$ is the total constant cost. At $N_j=2^{2^j}$ induction gives $D(N_j)\le A(k+1)^j$ with $A=D(2)+K/k$. Thus for large $R$ choose $j=\lfloor\log_{k+1}(R/A)\rfloor$. Injectivity implies $|B(R)|\ge\exp(cR^{\log_{k+1}2})$ for a constant $c>0$. This excludes every finite polynomial growth bound. Only the strong uniform reusable code obeys these hypotheses. In the original example both operands occupy different subgroups and all central inputs to a word contribute only linearly to central output. Ordinary algorithms can spend input-dependent time and use memory at the same spatial site.

A concrete enlargement adds signed coordinate permutations of determinant one to the matrices. Conjugating $Z^n$ routes it to either input shear up to a fixed choice of sign, giving the reusable code. This enlargement also contains the opposite shear. Acting on $(1,1)$ by $(u,v)\mapsto(u+v,v)$ or $(u,u+v)$ gives $2^j$ distinct outputs at depth $j$, since the larger coordinate identifies the last step and subtraction reverses it. Enumeration checks depth 18. This stronger exponential conclusion is specific to the enlargement.

# Reconstructing sites and order

Reduce all coordinates modulo $q=5,7,9$. Start with $a=u_t,b=u_t-u_{t-1}$. Alternate the operations $b_i\gets b_i-(La)_i/4$ and $a_i\gets a_i+b_i$. Each adjacent pair of layers is linked by persistence and all four neighbor links. This **supplied scheduling graph** includes conservative barriers, since the second operation only needs its own updated velocity, and overwriting a displacement must also wait for neighboring reads. No hidden extraction of the minimal causal graph is claimed.

Remove site and time labels, shuffle event identifiers and repeatedly strip minimal vertices. Complete initial slices and consecutive links recover the layers. Count four-cycles through each link in the bipartite graph of two successive layers. Base graphs have degree four and no simple triangles or squares. Indeed a closed word of length at most four must balance planar counts, and a reduced square changes height by one. Persistence links lie on four bipartite squares, one per neighbor, whereas each cross link lies on one. Following the unique maximum reconstructs trajectories. On a complete bipartite control the decoder abstains. The wave verifier uses $b=0$ initially and tests all ordered pairs including self-pairs. For distance $d$ the first coefficient is the shortest-path count times $4^{-d}$ for either zero previous frame or zero initial backward difference. Valid schedules are tested on one seeded pair of arrays per size. A violation exchanges one site's first kick and drift.

# Reducing the wave and testing feedback

On the finite groups with all coordinates reduced modulo $q=5,7,9,11$, reconstruct the central permutation and use the chart $X^xY^yZ^j$ from a chosen origin. For $w=\exp(2\pi i k/q)$ project with weights $w^{-j}/q$. A right $X$ step changes $j$ to $j-y$, so the forward term acting on the projected field is $w^{-y}f(x+1,y)$. The reverse term has the conjugate phase. Vertical shifts carry unit phase. The oriented product around a rectangle is $w^{ab}$. A change of local phase convention cancels around a loop. Compare the [Harper operator and Heisenberg walks](https://libra.unine.ch/entities/publication/10b8f77e-911a-4d4f-a141-e1f2ab5cf9b3).

Each sector uses a seeded real input and zero previous frame. Compare the projected full trajectory with the reduced evolution calibrated by the unit loop and with all phases set to one. Relative error is the square root of summed squared complex residuals divided by summed squared reference amplitudes, with the square root applied to the ratio. Loop tests include zero sides, three origins per size and sector, and conjugate sectors. They are algebraically dependent. The full evolution starts scaled by $4^{24}$ for exact integer updates.

For feedback use $q=7$, zero previous frame, source $A\delta_e$ and probe $\delta_{X^2}$. In unit ticks the isolated source energy is $A^2/2$. At each site and frame subtract the source-only and probe-only solutions from their joint solution. All runs use integers scaled by $4^{32}$. Superposition predicts exact zero. In the sensitivity control the presence of a nonzero source switches on an extra diagonal term of one at the origin in $L$ for both source-containing runs. The probe reaches that site at tick two and the changed update affects tick three. This tests detection of a changed propagation law. The separate delay and curvature experiment below uses a prescribed amplitude tag.


# Two cones from the same integer wave

## Scope and conclusion

Take the free torsion-free class-two group on two generators. In integer coordinates use
\[
(x,y,z)(a,b,c)=(x+a,y+b,z+c+xb).
\]
Use right steps by the two horizontal unit generators and their inverses. Set \(L=4I-\mathrm{Adj}\), with no degree normalization. Consider scalar waves with one common time step
\[
v_{j+1}=2v_j-v_{j-1}-Lv_j/4.
\]
All limits below concern the infinite group, or domains large enough that the relevant discrete backward neighborhoods do not encounter their boundaries. They concern this propagation law and a specified spatial readout. The group alone prescribes neither law nor readout.

In the dilation \((x,y,z,t)\mapsto(hx,hy,h^2z,ht)\), smooth pulses converge to a wave with speed \(1/2\) in Carnot–Carathéodory distance. The limiting scalar operator is degenerate in three spatial dimensions. Measurements that discard the central coordinate can exhibit an ordinary two-dimensional spatial wave. These facts separate three questions about a causal bound, a measurable front, and a full Lorentzian principal symbol.

## A controlled continuum limit

Write \(X=\partial_x\), \(Y=\partial_y+x\partial_z\) in physical coordinates. Then \([X,Y]=\partial_z\). The four discrete shifts after dilation are exactly the flows of \(\pm X,\pm Y\) for time \(h\). For smooth sampled data \(P_h f\),
\[
L P_h f=-h^2P_h(X^2+Y^2)f-\frac{h^4}{12}P_h(X^4+Y^4)f+O(h^6).
\]
For compactly supported smooth displacement \(f\) and velocity \(g\), take
\[
v_0=P_h f,\qquad v_1=(I-L/8)v_0+hP_hg.
\]
If \(u_{tt}=(X^2+Y^2)u/4\) has those initial data, then for any fixed \(T\)
\[
\max_{0\le jh\le T}\|v_j-P_hu(jh)\|_{2,h}=O_T(h^2),\qquad
\|w\|_{2,h}^2=h^4\sum_{p}|w(p)|^2.
\]

**Proof.** Use the nonnegative Friedrichs operator \(H=-(X^2+Y^2)/4\) on Haar volume \(dx\,dy\,dz\). Spectral calculus gives the cosine and sine solution. It is smooth for these data. Indeed left translations preserve the form, hence their infinitesimal generators commute with the propagators on their domains. Taking products of these right-invariant derivatives controls all local Sobolev norms because the fields form a frame. Time derivatives are controlled by powers of \(H\). The energy argument below keeps the solution in a fixed compact region for bounded times. Consequently the recurrence residual from sampling the solution is \(O_T(h^4)\) in the stated norm, and the start error is \(O(h^3)\). The lattice operator \(M=I-L/8\) has spectrum in \([0,1]\) since \(0\le L\le8I\). The initial error at step one is multiplied at step \(j\) by the Chebyshev polynomial \(U_{j-1}(M)\). A residual at step \(i\) is multiplied by \(U_{j-1-i}(M)\). The identity \(U_k(\cos\theta)=\sin((k+1)\theta)/\sin\theta\) bounds these norms by \(k+1\). Thus the total is \(O(jh^3+j^2h^4)\), proving the claim. There is no assertion of pointwise kernel convergence for a one-site impulse.

## Sharp onset for a specified measurement

Let \(d\) minimize horizontal path length with \(X,Y\) orthonormal, so admissible paths satisfy \(dz=x\,dy\). This metric is complete. Bounded lengths bound all three coordinates, and short horizontal paths plus rectangular loops generate neighborhoods in the ordinary topology.

Choose nonzero nonnegative smooth compactly supported displacement \(f\) and receiver weight \(b\) with disjoint supports, and zero velocity. Write \(D=d(\operatorname{supp} f,\operatorname{supp} b)\). Then
\[
\inf\{t>0:\langle b,\cos(t\sqrt H)f\rangle\ne0\}=2D.
\]

**Lower bound on time.** Let \(c=1/2\), \(\nabla_H=(X,Y)\), and \(e=(u_t^2+c^2|\nabla_Hu|^2)/2\). Then \(e_t=\mathrm{div}_H(c^2 u_t\nabla_Hu)\) and the flux norm is bounded by \(ce\). The distance \(\rho\) to the initial support satisfies \(|\nabla_H\rho|\le1\) weakly, by testing along every constant horizontal unit flow. Integrate against a bounded smooth increasing cutoff of \(\rho-ct\) vanishing on the negative half-line. Integration by parts gives a nonpositive derivative of the weighted energy. One may first cut off at large distance with horizontal derivative \(O(1/R)\) and then pass to infinity using finite total energy. The exterior energy stays zero and integrating \(u_t\) gives the support bound.

**Upper bound on time.** The heat kernel of \(X^2+Y^2\) satisfies \(4s\log p_s(p,q)\to-d(p,q)^2\) uniformly on compact sets by [Neel and Sacchelli, Theorem 1.2, equation (3a)](https://arxiv.org/pdf/2012.12888#page=5). Completeness gives their localization hypothesis. For \(e^{-sH}\) the heat time is \(s/4\). Integrating against \(b,f\) therefore gives
\[
\lim_{s\downarrow0}s\log\langle b,e^{-sH}f\rangle=-D^2.
\]
For the lower estimate use small neighborhoods of points where both weights are positive on their respective neighborhoods and the separation is arbitrarily close to \(D\). On the other hand scalar Gaussian integration and the spectral theorem give
\[
\langle b,e^{-sH}f\rangle=(\pi s)^{-1/2}
\int_0^\infty e^{-t^2/(4s)}\langle b,\cos(t\sqrt H)f\rangle\,dt .
\]
If the detector vanished up to any \(T>2D\), its uniform bound \(\|b\|_2\|f\|_2\) would force the heat logarithmic limsup to be at most \(-T^2/4<-D^2\), a contradiction. This gives the first support time without assuming a fixed sign for the wave or a nonzero signal exactly at the boundary.

**A convergent lattice protocol.** Measure \(A_h(j)=h^4\sum(P_h b)v_j\). At fixed physical support sizes this approximates the detector trace with uniform error \(O_T(h^2)\) by the norm estimate and midpoint quadrature. Stop at the first \(|A_h(j)|>h\) in fixed dimensionless units. More generally use a threshold tending to zero with \(h^2=o(\text{threshold})\). The stopping time in physical units tends to \(2D\). Before arrival the error is smaller than threshold, and any interval just after arrival contains a nonzero value with a neighborhood detectable for all sufficiently small meshes. A fixed noise floor or an arbitrary signed receiver can invalidate this statement. Shrink the physical source and receiver radii only after this limit. For two radius-\(r\) supports containing their respective centers the time bias relative to twice the center distance is at most \(4r\).

## Measurements that discriminate

From the identity to \((x,0,0)\) the limiting time is \(2|x|\). To \((0,0,z)\) it is \(4\sqrt{\pi|z|}\). Indeed the projected path is a closed planar curve with signed area \(\oint x\,dy=z\). The isoperimetric bound \(4\pi|z|\le\ell^2\) holds even for signed area by subtracting the mean and applying Cauchy–Schwarz and the periodic Wirtinger inequality in arclength. A circle through the origin attains it. Quadrupling a small central separation doubles the limiting time. In a smooth nondegenerate static spatial metric the local ratio tends to four along any regular coordinate line. The local comparison needs regular coordinates and clocks with finite nonzero rates.

A different measurement, the earliest **exactly nonzero** lattice sample from unit point displacement with the prescribed zero-velocity start, sees ordinary word distance. At distance \(n\ge1\) the first coefficient equals the number of shortest words divided by \(2\cdot4^n\), since the only contributing term uses adjacency at every step. It is bounded by \((1/2)(3/4)^{n-1}\) by counting nonbacktracking paths. The horizontal first time is \(|x|\) after scaling. Central word length for integer \(m\ne0\) is \(4\sqrt{|m|}+O(1)\). If a loop has \(2a\) horizontal and \(2b\) vertical steps, its width is at most \(a\), hence its signed area has magnitude at most \(ab\). Conversely take width \(a=\lceil\sqrt{|m|}\rceil\), fill \(\lfloor|m|/a\rfloor\) rows, then add the remaining partial row, increasing perimeter by at most two. Thus the central microscopic onset scales to \(4\sqrt{|z|}\). Both measurements have weight-two central scaling, yet they disagree on the speed and shape.

The space-time principal form is
\[
\tau^2-\tfrac14[\xi_x^2+(\xi_y+x\xi_z)^2].
\]
It has rank three in four dimensions at every point. The spatial null covector \(dz-x\,dy\) is invisible to first-order propagation despite accessibility of the center through commutators. Regular coordinate changes and nonvanishing scalar rescalings preserve rank. This excludes a nondegenerate 3+1 Lorentzian principal operator on these same variables. Rank alone would not distinguish this from a frozen spectator coordinate. The bracket spanning the missing direction and the finite central arrival do.

For any fixed finite symmetric collection of steps with nonnegative constant weights, a step \((a,b,c_0)\) has dilated logarithm \(h(aX+bY)+h^2(c_0-ab/2)\partial_z\). Pairing with its inverse and dividing by \(h^2\) leaves only \((aX+bY)^2\) in the limit. Extra fixed central steps do not restore rank. This assertion concerns the formal generator. A stable time step must still be checked for each choice. Long jumps, mesh-dependent weights, extra fields and changed scalings fall outside this argument.

As a control, integrating a compact pulse over \(z\) exactly gives the ordinary 2+1 wave equation of speed \(1/2\), since all central derivatives integrate to zero. Summing over the center on the lattice similarly gives the square-lattice rule. Thus a circular front in the projection cannot diagnose three spatial directions. Homogeneous volume scales as \(r^4\) from the dilation Jacobian, although the spatial manifold has dimension three and the horizontal symbol has rank two.

## Independent frequency check

For \(\lambda>0\) take \(e^{i\lambda z}e^{-\lambda x^2/2}\), independent of \(y\). Direct differentiation gives \((X^2+Y^2)f=-\lambda f\). Its exact continuum temporal factor is \(\cos(t\sqrt\lambda/2)\). The lattice sector obeys the exact one-dimensional recurrence
\[
w_{j+1}(x)=(1+\tfrac12\cos(\lambda hx))w_j(x)
+\tfrac14[w_j(x-h)+w_j(x+h)]-w_{j-1}(x).
\]
The start is the even-in-time half of the right side before subtracting the previous value. The test uses the infinite-lattice recurrence on a domain padded beyond the past of every receiver. These generalized modes are extended in \(y,z\), so this is a separate check from the compact-pulse theorem.

Run `python3 modes.py` here to regenerate `modes.json`. The test compares the entire interval \(|x|\le1\) at time two for five resolutions from \(h=1/16\) to \(1/256\). Each of the 16 refinement ratios gives order between 1.95 and 2.05. The finest-grid root mean square errors are

| Central frequency | RMS error | Last observed order |
|---|---:|---:|
| 1 | 6.76e−7 | 1.999 |
| 4 | 4.00e−6 | 1.999 |
| 9 | 1.65e−6 | 1.999 |
| 16 | 1.86e−5 | 1.998 |

This checks the constant and scaling of a center-sensitive branch. It does not measure a localized front, establish a unique microscopic model, or identify the scalar field with electromagnetism.


# Does the word distance predict what a point detector sees?

**Answer.** The earliest nonzero impulse response recovers the unit word distance exactly for the specified positive, one-tick couplings. Realistic changes to the readout already break this equivalence in a noiseless model. A detector with a finite threshold can return times that violate the triangle inequality. Even ideal first arrivals cannot establish a unique microscopic transition law.

## Operational definitions

Let H be the free nilpotent group of class two on X and Y, with central Z = XYX⁻¹Y⁻¹. The baseline prediction d(g,h) is the shortest word for g⁻¹h using X,Y and their inverses at cost one. Work on the infinite group, with common clock, known emission time, unit impulse amplitude and calibrated receiver, and no source backreaction. Left invariance reduces arbitrary pairs to experiments from the identity e. The exponent of Z alone does not measure distance. For example, reaching Z takes four letters while reaching Z⁷ takes twelve.

The forward signal computation never queries a shortest-path table for its dynamics. Prepare u₋₁ = 0 and u₀ = δₑ. Write R_s u(g) = u(gs). Use the reversible real recurrence

    u(t+1) = 2u(t) − u(t−1) + Σ_s a_s [R_s + R_s⁻¹ − 2I] u(t),   s = X,Y,Z.

Baseline coefficients are (1/4,1/4,0). Controls weaken Y to 1/16 or add a Z coupling 1/256 with X,Y unchanged. In every case the positive spatial operator has norm at most 4Σa_s < 4. This follows termwise by unitarity. The preparation includes a velocity component. It is fixed across models. All predicted waveforms are synthetic.

For η > 0, Tη(g) is the first integer tick with |u(t,g)| ≥ η. At η = 0 use the first **strictly nonzero** response. No crossing by t = 18 is right-censored, not labelled an infinite distance. Ratios η are relative to the emitted unit amplitude. The baseline target set is the entire closed ball of radius 12, including e.

## Exact wavefront proof

For a given support of positive couplings, let d be the associated one-tick word distance. The recurrence cannot spread support farther than one edge per tick. For d(e,g) = t > 0 the onsite terms vanish at g in the update from t−1. Each remaining nonzero contribution comes from a neighbor at distance t−1. Induction gives

    u(t,g) = Σ_{shortest paths e→g} ∏_{edges along the path} a_edge > 0.

Hence T₀(g) = d(e,g), with an amplitude sensitive to both the coupling weights and the number of shortest paths. With phase-changing couplings destructive interference can defeat the strict inequality. This proof also explains what is assumed. Unit propagation time per allowed step and positive leading coefficients are dynamical inputs. No intrinsic physical clock follows from the algebra.

In the baseline model each site at distance r has leading amplitude at least 4⁻ʳ. On Xʳ the geodesic is unique, so this bound is sharp. Thus 2⁻²⁴ is exactly the highest threshold that preserves every arrival in the radius-12 ball. For the weakened Y control, the analogous bound is 16⁻ʳ, attained at Yʳ. No fixed nonzero threshold preserves arbitrarily distant ideal wavefronts on this group with this source.

## Exact numerical results

The finite sample comprises **8,871** sites. Columns compare observed arrival with the **original** baseline distance and sum to the sample size. Every row uses the same observation window.

| Dynamics | Threshold | Earlier | Equal | Later | Censored |
|---|---:|---:|---:|---:|---:|
| Baseline | 0 | 0 | 8,871 | 0 | 0 |
| Baseline | 2⁻²⁴ | 0 | 8,871 | 0 | 0 |
| Baseline | 2⁻¹⁶ | 0 | 2,567 | 6,304 | 0 |
| Baseline | 2⁻¹² | 0 | 731 | 8,132 | 8 |
| Baseline | 2⁻⁸ | 0 | 135 | 5,880 | 2,856 |
| Weaken Y | 0 | 0 | 8,871 | 0 | 0 |
| Weaken Y | 2⁻²⁴ | 0 | 2,551 | 6,036 | 284 |
| Add weak Z | 0 | 1,074 | 7,797 | 0 | 0 |
| Add weak Z | 2⁻⁸ | 2 | 167 | 5,862 | 2,840 |

At η = 2⁻⁸ the baseline detector reports Tη(X⁴) = 4 and Tη(X⁸) = 17. By left invariance the transit time from X⁴ to X⁸ for a freshly emitted unit pulse is also 4. Hence 17 > 4+4. Active relays that reamplify and relaunch pulses change the instrument. They would operationally define a different cost.

Adding an arbitrarily small positive one-tick central channel makes T₀(Z) = 1 instead of 4. At fixed positive threshold the new leading pulse can disappear. For example the weak Z model gives T₀(Z²) = 2 but Tη(Z²) = 6 at η = 2⁻⁸. The original baseline ideal arrival there is also 6. A single agreement can hide a shortcut.

## Inverse test with independent probes

Treat the baseline impulse response's measured T₀ as data. Consider 63 deterministic delay networks. X and Y delays independently take 1, 2, 3 ticks in either direction. The additional channel is absent, moves by Z or Z⁻¹ in 1 to 5 ticks, or moves by Z⁷ or Z⁻⁷ in 6 ticks. Each node immediately forwards a pulse, with no cancellations. First arrivals minimize total delay because each path realizes its sum of edge delays and no pulse can arrive without some path. This separate model family is compared only on timing. A reduced wave amplitude coefficient is not interpreted as a longer edge delay.

Use only X, X⁻¹, X², X⁻² and the four corresponding Y probes for calibration. All seven central-channel choices with X,Y delays equal to one survive. Freeze those choices, then compare on the remaining 8,862 non-source sites. These are deterministic, spatially related holdouts. No claim of statistical independence or prospective registration is made.

| Optional channel | Errors on holdout | Predicted T(Z) | Predicted T(Z⁷) |
|---|---:|---:|---:|
| None | 0 | 4 | 12 |
| Z at 1 | 1,074 | 1 | 7 |
| Z at 2 | 6 | 2 | 12 |
| Z at 3 | 2 | 3 | 12 |
| Z at 4 | 0 | 4 | 12 |
| Z at 5 | 0 | 4 | 12 |
| Z⁷ at 6 | 44 | 4 | 6 |

**Identifiability boundary.** A Z channel costing ≥4 can always be replaced by the commutator path with no larger cost. Thus the three perfect fits agree on *every pair*, even with unlimited exact first-arrival data. Their same-cost path multiplicities or late echoes may differ. Conversely, the Z⁷ channel fits every site within radius 5 because a path using it already costs 6. Local agreement cannot certify a global distance. For any finite radius r one can select a central element farther than r+1 and introduce a shortcut at cost r+1. Even models inducing distinct global distances then agree on all source-to-site tests up to r.

## Reproduction and interpretation

Run `python3 distance.py` (Python 3.9+, standard library) to regenerate `distance.json`. The wave program represents 256ᵗ u(t) as arbitrary-precision integers. It uses normal form XˣYʸZʷ, where right multiplication by X changes w to w−y. The independent Dijkstra oracle uses upper triangular matrix coordinates (x,y,z), where z = w+xy and a Y step changes z to z+x. The wave is propagated on the full finite support through tick 18 without spatial boundary conditions. Only storage of arrivals outside the target set after tick 12 is suppressed. Assertions compare the complete ideal time dictionaries through tick 12 for all three dynamics, including the 9,173-site support with the central channel, and check axial amplitudes, the triangle violation and the inverse-test counts.

These experiments establish a conditional method for measuring a word metric and two obstructions to its unique physical identification. They neither measure real space nor infer the choice of generators from group multiplication alone.


# Return probability detects the commutator's period

Let H be the free nilpotent group of class two generated by X,Y. Write Z = XYX⁻¹Y⁻¹. At every step stay with probability 1/2 or right multiply by each of X, X⁻¹, Y, Y⁻¹ with probability 1/8. Let p∞(n) denote return probability and pₘ(n) return after imposing Zᵐ = 1. Only the center is quotiented. No metric, ambient Euclidean space or independent Z move is supplied. The comparison walk on ℤ³ chooses among its six neighbors uniformly when it moves.

**Result.** With τ = n/m, the crossover is governed by time divided by period. In the joint limit n,m → ∞ with n/m → τ ∈ (0,∞),

    p∞(n) ~ 4/n²,
    pₘ(n)/p∞(n) → R(τ) = Σ_{k∈ℤ} sech²(4πk/τ).

At fixed m, pₘ(n) ~ 2/(πmn). Thus the limiting spectral dimensions are 4 and 2. The control ℤ³ gives 3. A dimension near 3 at a single scale can also occur during crossover. These are diffusion properties of a specified group and walk, without a physical spacetime identification. The proof below specializes classical area and Fourier methods. No novelty claim is intended.

## Numerical test

The effective dimension is 2 log₂[p(n)/p(2n)]. H/m denotes the central quotient.

| n → 2n | H | ℤ³ | H/1 | H/8 | H/16 | H/32 | H/64 |
|---|---:|---:|---:|---:|---:|---:|---:|
|16 → 32|4.3400|3.0697|2.0057|4.3071|4.3399|4.3400|4.3400|
|32 → 64|4.2260|3.0232|2.0012|3.5025|4.1881|4.2260|4.2260|
|64 → 128|4.0681|3.0098|2.0003|2.1853|3.3121|4.0278|4.0680|
|128 → 256|4.0302|3.0046|2.0001|2.0011|2.1550|3.2585|3.9888|

| n | n²p∞(n) | pₙ⁄₈(n)/p∞(n) | max relative discrepancy from R(n/m) |
|---|---:|---:|---:|
|32|4.52041|1.26090|11.465%|
|64|4.17979|1.29978|4.289%|
|128|4.08232|1.31673|2.013%|
|256|4.03978|1.32501|0.984%|

R(8) = 1.33322174. The last column covers m = 1,2,4,8,16,32,64. No coefficients were fitted. Finite time dominates numerical error. At n = 256 the infinite-group probability is 0.00006164217856694544.

## Proof of the scaling law

**Word reduction.** Commuting letters puts each word uniquely in XˣYʸZᶜ form. To see uniqueness, multiplication on triples adds x,y and sends c to c+c′−yx′. This associative law realizes the presentation and distinguishes all normal forms. Thus x,y are exponent sums derived from the word. Right multiplication by X changes c by −y, and Y preserves c. On horizontal loops c is the signed area. For open paths twice the area closed by the chord is A = 2c+xy.

**Horizontal bridge.** Put bₙ = p₁(n) and let Gₙ(ξ) be the conditional expectation of exp(2πiξc) given horizontal return. The horizontal step covariance is I/4. The lattice local central limit estimate follows by Fourier inversion of (1/2 + (cos u + cos v)/4)ⁿ. Its only maximum on the torus is 1 at zero, and the quadratic term is −(u²+v²)/8. Rescaling by √n and using a Gaussian majorant gives bₙ ~ 2/(πn), supₓ P(Sₙ=x) ≤ C/n and the Gaussian density approximation uniformly at rescaled points. The same argument in three coordinates gives the control exponent 3/2.

For any uₙ → u, Gₙ(uₙ/n) → φ(u) = (πu/4)/sinh(πu/4), with φ(0)=1. Here are details for the area step. Split the walk into K nearly equal consecutive blocks, K fixed ≥ 2. The horizontal vertices scaled by √n, conditioned to return, converge to a Brownian bridge with covariance parameter I/4. This follows from the ordinary central limit theorem for the first K−1 increments weighted by the last block's return kernel divided by bₙ, bounded for fixed K by the preceding estimate. Replacing each block by its chord loses its internal signed area. For L steps the unconditioned second moment of that area is O(L²) by orthogonality of the martingale increments Sⱼ ∧ ΔSⱼ / 2. Conditioning on total return increases this bound by at most a constant independent of K because the complementary walk has length at least floor(n/2). Different internal areas have zero cross moment by reversing one block's increments, preserving displacement and negating its area. Hence the rescaled area error has second moment O(1/K). First let n grow, then K. Brownian polygon areas converge to the stochastic area by the stochastic integral definition, since the antisymmetric sum cancels the midpoint correction. [Lévy's conditional area formula, Eq. (2.2)](https://arxiv.org/pdf/1108.0768#page=6) at the origin with time 1/4 gives φ.

**Uniform control of the other frequencies.** On ℓ²(ℤ²) let U,V be horizontal shifts with the X edge weighted by exp(−2πiξy) and Y edge unweighted. Their commutation phase is exp(±2πiξ). The positive contraction P = I/2 + (U+U*+V+V*)/8 has diagonal element ⟨δ₀,Pⁿδ₀⟩ = bₙGₙ(ξ). For a unit vector f, put a = ‖Uf−f‖ and b = ‖Vf−f‖. Then

    ⟨f,(I−P)f⟩ = (a²+b²)/8,
    2|sin(πk²ξ)| = ‖(UᵏVᵏ−VᵏUᵏ)f‖ ≤ 2k(a+b).

For δ = dist(ξ,ℤ)>0 take k = floor((2δ)^(−1/2)). Then 1/8 ≤ k²δ ≤ 1/2 and ‖P‖ ≤ 1−δ sin²(π/8)/8. Applying this norm bound to half the powers and bounding the remaining diagonal by b_{floor(n/2)} via absolute path weights gives 0 ≤ Gₙ(ξ) ≤ C exp(−c₀nδ) for some c₀>0. This step supplies the domination needed for local probabilities, beyond weak bridge convergence.

**Inversion.** The ratio p∞/bₙ integrates Gₙ over [−1/2,1/2]. Thus n p∞/bₙ → ∫φ(u)du = 2π. The ratio pₘ/bₙ averages Gₙ at the m equally spaced frequencies. At fixed m only the zero mode survives. At n/m → τ > 0, center these frequencies around zero and use the exponential bound to get n pₘ/bₙ → τ Σⱼ φ(jτ). Finally φ is the Fourier transform with 2π convention of 2π sech²(4πx), by substituting v = exp(8πx) in the transform and evaluating the beta integral. Poisson summation gives R. Its extremes are 1 as τ → 0 and τ/(2π) to leading order as τ → ∞.

## Reproduction and uncertainty

Run `python3 run.py` with Python 3.9+ and C++17. It compiles in a temporary directory and writes `results.json`. No external packages are required.

* `walk.cpp` propagates the half-time law to h = 128 and sums squares for n = 2h by symmetry of the walk. It folds c modulo each m before squaring. The support bounds come from all predecessor states. Reversal of step order negates A at fixed endpoint. Square symmetries preserve A up to sign. These facts allow storage of x ≥ y ≥ 0 and A ≥ 0. The parity A ≡ xy (mod 2) is retained. There is no spatial cutoff or sampling error.
* Binary64 arithmetic uses only positive sums, dyadic scaling and squaring. Each nonzero half-time probability is at least 2⁻³⁸⁴ before rounding, so even the squares stay normal. Recurrence rounding depth ≤ 384. Each step adds at most its prior length to |A|, hence |A| ≤ 8128. A residue modulo 64 takes at most 128 sequential terms then six pair reductions. Squaring doubles the accumulated depth plus one. Final binary tree accumulation costs ≤ 64 more. Thus a conservative relative bound under round-to-nearest is (1−2⁻⁵³)⁻¹²⁰⁰−1 < 1.4 × 10⁻¹³ per return probability. This bound excludes display rounding. The Brownian series tail is below 10⁻¹⁶ before floating-point evaluation.
* `run.py` independently propagates integer weights for full words in normal form through step 32 without symmetry reduction. Maximum relative difference for all even times and periods was 4.45 × 10⁻¹⁶ or smaller. The period-one return also agrees with exact integer balanced-word counts on ℤ² at all output times to 3.34 × 10⁻¹⁶. The ℤ³ control uses the same balanced-word method. Maximum half-time mass error was below 2.23 × 10⁻¹⁶.


# Two reversible generators realize any positive integer growth dimension

**Countermodel.** A rotor of order m and one repeatable edit produce volume dimension m, spectral dimension m and a nondegenerate m-dimensional long-wave scalar operator. Taking m = 3 gives all three tests in three dimensions. This construction supplies an internal cyclic order and independent commuting edit histories. The dimension is inherited from these choices. It makes no claim of spontaneous selection, and does not satisfy the original class-two shear relations.

## Minimal specification and hidden resources

Start with a cyclic control state of period m. One operation R advances it and another A records an edit at the current control state. Allow inverse operations. Two histories represent the same state precisely when they have the same final control state and the same net number of edits at each control state. This equivalence relation is substantive. It assumes signed, unbounded, independently distinguishable, commutative memories and an observer able to distinguish the final rotor state. There is no input distance or prescribed spatial embedding. Assign unit cost to each forward or inverse action.

Conjugating A by R gives m edit generators. They commute, and any finite word can be rearranged into a product of their powers followed by a rotor residue. The equivalence rule makes the normal form unique. Thus the group is the restricted wreath product of the integers by the finite cyclic group, here simply

$$
G_m=\mathbb Z^m\rtimes C_m,\qquad (v,h)(w,j)=(v+P^h w,h+j),
$$

where P cyclically shifts the standard basis. Right multiplication by A changes v by $e_h$ and R only changes h. Coordinates appeared through normal form, but the rank already entered through independence. The generator R alone becomes trivial for m = 1. For m = 2 its inverse is identical. The diffusion and wave operators below still count all four oriented choices with multiplicity.

For m greater than one the commutator $RAR^{-1}A^{-1}$ edits by $e_1-e_0$. This is not invariant under R, so it is not central. Consequently even the countermodel at m = 3 cannot replace the Heisenberg group when the class-two commutator relation is required. Conversely, if the only data were two repeatable reversible transformations, that extra relation would require evidence.

**Identifiability control.** Keep the same m and identify edits made at any two positions. The group becomes $\mathbb Z\times C_m$ with growth dimension 1. Identifying only the uniform vector with zero instead gives $(\mathbb Z^m/\langle(1,\ldots,1)\rangle)\rtimes C_m$ of growth dimension $m-1$ for m at least 2. Indeed the first $m-1$ basis images span freely and the final one is minus their sum. Word length bounds each normal coordinate by a constant times radius and conversely all coordinates can be edited with linear total cost. Thus knowing the exact rotor period still fails to select a dimension. One must also know which histories are distinguishable.

## Exact volume and limiting metric

Let S be the support of v and let $c(S,h)$ be the shortest number of rotations starting at 0, visiting S and ending at h. Then

$$
\ell(v,h)=\|v\|_1+c(S,h),\qquad 0\le c(S,h)\le 2m .
$$

At least the first term in edits and the second term in rotations are unavoidable. Editing each coordinate to its final value on its first visit attains the bound. One circuit followed by travel to h proves the uniform bound. By left translation the difference between any pair's word distance and the projected ℓ¹ distance is at most 2m. At fixed m under large-scale rescaling the finite rotor collapses and the metric tends to ℝᵐ with ℓ¹ norm. This limiting metric has a polyhedral unit ball, despite the isotropic leading wave symbol below.

For a fixed support of size j there are $2^j\binom{r-c}{j}$ nonzero signed assignments of total absolute value at most $r-c$, by positive composition counting. Count the contribution as zero for $r-c<j$. Summing gives

$$
V_m(r)=\sum_{h,S}2^{|S|}\binom{r-c(S,h)}{|S|}
=\frac{m2^m}{m!}r^m+O_m(r^{m-1}).
$$

Only full support contributes at order m. This is an exact leading coefficient and exponent at fixed m. The convergence need not be uniform as m grows.

## Diffusion and waves from the same four choices

Fix the symmetric generator Laplacian L as four times identity minus the sum of the four right actions. Fourier transformation of v, with momentum $k\in[-\pi,\pi]^m$, gives

$$
L(k)=D+\operatorname{diag}(2-2\cos k_h),\qquad
D=2I-P-P^{-1}.
$$

The constant rotor vector has eigenvalue zero for D. For m at least 2 the gap to the other modes is $4\sin^2(\pi/m)$. The only zero of L(k) is at zero momentum because both quadratic forms are nonnegative and the first requires a constant vector. For fixed m the simple lowest eigenvalue and its spectral projector vary smoothly nearby. Denoting $v_h=k_h^2$ and using the inverse of D on the orthogonal complement of the constant vector, extended by zero on constants as $D^+$, one obtains

$$
\lambda_0(k)=\frac{|k|^2}{m}-\frac{\sum_h k_h^4}{12m}
-\frac{v^T D^+ v}{m}+O_m(|k|^6).
$$

Indeed, normalize the eigenvector to have mean 1. Its first correction is $-D^+v+O_m(|k|^4)$ by projecting the eigen-equation onto the mean-zero subspace. Taking the mean of the same equation yields the stated expansion. For m = 1 the inverse term is zero.

The lazy walk transition is $I-L/8$. Its spectrum is in [0,1] by the triangle inequality on four unitary shifts. The origin return probability integrates the rotor (0,0) entry of its nth power over normalized momentum. The lowest-band projector contributes $1/m$ at k = 0. All other bands and the region away from zero are exponentially suppressed by compactness. At $k=u/\sqrt{n}$, the lowest-band factor tends to $\exp(-|u|^2/(8m))$ with integrable Gaussian domination locally because the leading quadratic form is positive definite. Gaussian integration gives

$$
p(n)\sim\frac{1}{m}\left(\frac{2m}{\pi n}\right)^{m/2}.
$$

Thus the spectral dimension is m. For the wave rule $U_{t+1}=2U_t-U_{t-1}-LU_t/4$, the dispersion satisfies $4\sin^2(\omega/2)=\lambda/4$. The lowest branch has $\omega=|k|/(2\sqrt{m})+O_m(|k|^3)$. In the low-momentum acoustic sector, scaling space and time by the same small factor therefore gives the continuum symbol of $\partial_t^2 U=\Delta U/(4m)$. Other rotor branches remain gapped at fixed m. This is a statement about a chosen scalar wave and sector. It supplies neither Maxwell constraints nor dynamical gravity.

**Finite-scale discriminant.** At fixed momentum norm ρ, an equal-component diagonal momentum makes the potential constant. Its lowest eigenvalue is exactly $4\sin^2(ρ/(2\sqrt m))$. For the axis direction one needs $(D^+)_{00}=(m^2-1)/(12m)$. To see this, the function $g_j=g_0-j(m-j)/(2m)$ on the rotor solves $Dg=e_0-\mathbf1/m$ and zero mean fixes $g_0$. Hence

$$
\lim_{ρ\to0}\frac{\lambda_{\mathrm{diagonal}}-\lambda_{\mathrm{axis}}}{ρ^4}
=\frac{m^2+m-2}{12m^2}.
$$

At m = 3 this is 5/54. For a standard cubic nearest-neighbor Laplacian scaled by 1/3 to match leading speed, the corresponding contrast is 1/54, by expanding its cosine symbol. A measurement of this higher-order difference could reject one of the two specified discrete models even though their limiting dimensions and leading velocities agree. It does not select a unique microscopic law among all possible lattices.

## Computation

Run python3 alternative.py to regenerate alternative.json. The direct BFS explores the four choices through radius 11. An independent algorithm solves the finite rotor covering problem by BFS on visited subsets and final positions, minimizes over supersets, then sums the counting formula using exact integers. Counts agree for all 12 radii and all tested orders. The table gives direct counts and $\log_2[V(2r)/V(r)]$.

|m|V(11)|r = 8|r = 128|r = 32768|
|---:|---:|---:|---:|---:|
|1|23|0.95693|0.99719|0.99999|
|2|406|2.16516|2.01124|2.00004|
|3|3,305|3.42463|3.03093|3.00012|
|4|13,168|4.94715|4.06806|4.00026|
|5|35,619|6.34129|5.11651|5.00045|
|6|61,282|7.68657|6.18245|6.00070|
|8|99,816|9.44387|8.35511|8.00136|
|10|113,174|10.17906|10.58646|10.00225|

A Jacobi eigensolver independently checks the lowest-band prediction. At m = 3 and ρ = 0.0125 the measured quartic contrast is 0.09258925 versus 0.09259259 in the limit. All eight orders agree with theory within 0.0001 there. The JSON growth rows list volume, doubling exponent and ratio to leading volume. Wave rows list ρ, axis and diagonal eigenvalues, their approximating speeds $\sqrt{\lambda}/(2ρ)$ and quartic contrast. The return asymptotic is analytic. No random-walk simulation or external physical measurements were used.


# Test 4. Does a reversible scalar wave generate source-free electromagnetism?

**Verdict.** The scalar recurrence carries one oscillator at each nonzero ordinary character. A Maxwell field in three commuting spatial directions carries two independent transverse oscillators. The Heisenberg relations do yield a consistent gauge complex *after* one chooses additive edge potentials and loop measurements. Even this enlargement has a different long-wave spectrum from cubic vacuum Maxwell theory. The original scalar model supplies neither the additional independent preparations nor the choice of a gauge-field action.

The character arguments use finite quotients or generalized plane waves. Readouts are linearized at a stationary homogeneous vacuum, commute with spatial and temporal translations and act on those modes, as finite stencils do. Mode-wise weighted estimates assume translation-invariant uniformly bounded coercive weights.

## Test contract and degrees of freedom

On the discrete free class-two group on two generators, let X,Y act by right shifts of the field argument, with $XY=ZYX$ and Z central. A coordinate realization useful only for computation is $(x,y,z)(u,v,w)=(x+u,y+v,z+w+xv)$. Write $\delta_U=U-I$ and use the counting inner product. The positive generator Laplacian and the specified recurrence are

$$
L=\delta_X^*\delta_X+\delta_Y^*\delta_Y,\qquad
u_{t+1}=2u_t-u_{t-1}-Lu_t/4 .
$$

The bound $0\le L\le 8I$ follows from unitarity. The update is reversible by solving for the previous field. Its conserved quadratic form is $\|u_t-u_{t-1}\|^2/2+\langle Lu_t,u_{t-1}\rangle/8$ for real fields, by taking the inner product with $u_{t+1}-u_{t-1}$. Conservation tests the integrator, not the spin of the field.

Ordinary one-dimensional characters force $Z=1$. Put $X=e^{ik_x}$, $Y=e^{ik_y}$ and $p^2=|\delta_X|^2+|\delta_Y|^2$. Then $4\sin^2(\omega/2)=p^2/4$. The two initial values per site are the position and velocity data of one second-order oscillator. The two time-frequency signs are shared by every real oscillator. At fixed generic k and **positive** frequency the eigenspace is complex dimension one; real fields impose conjugacy on the opposite sign and opposite momentum. No differentiable translation-equivariant readout linearized at a homogeneous vacuum can map that mode onto two independent transverse polarizations at the same k and frequency. Derivatives and delayed copies only multiply the same amplitude. This is a linear-response obstruction, allowing neither a hidden second field nor symmetry breaking in the readout.

The tempting assignment $E=(\delta_Xu,\delta_Yu)$ is longitudinal. Its Gauss residual is $Lu$, generically nonzero. Moreover the apparent square in X,Y is an open path on this group. A naive curl on a gradient gives $(XY-YX)u=(Z-I)YXu$. Central sectors beyond ordinary characters exist but do not transform as extra copies of the same ordinary momentum. On an M-site quotient, the scalar recurrence has $M-1$ nonconstant oscillators altogether. The finite controls below test the whole quotient as well as its ordinary characters.

## A gauge complex from the relator words

Make a new assumption. Assign a real potential to each oriented generator edge, with reversed edge contributions negated, and read circulation on closed words. A vertex potential $f$ adds its endpoint difference to each edge. This change cancels on every closed word. The resulting redundancy is the linearized abelian gauge transformation. A choice of compact phases, charge normalization and quantum dynamics would require more assumptions.

First allow an **independent** central edge c, alongside a,b on X,Y, respectively. The paths XY and ZYX have the same endpoint. The two commuting relations XZ=ZX and YZ=ZY close two further loops. Subtracting line integrals gives

$$
D(a,b)=(I-ZY)a+(X-Z)b,\qquad D(\delta_X f,\delta_Y f)=\delta_Z f,
$$

$$
d_0 f=(\delta_X f,\delta_Y f,\delta_Z f),\quad
d_1(a,b,c)=\bigl(D(a,b)-c,\ -\delta_Z a+\delta_X c,\ -\delta_Z b+\delta_Y c\bigr),
$$

$$
d_2(F,G,H)=\delta_Z F+D(G,H).
$$

The identity for D and centrality give $d_1d_0=0$ and $d_2d_1=0$ exactly. A consistent vacuum-like evolution, **chosen** using Euclidean inner products on these cells and $v=1/2$, is

$$
\dot B=-v d_1 E,\qquad \dot E=v d_1^* B.
$$

It conserves the sum of squared norms and preserves $d_0^*E=0$ and $d_2B=0$ when initially satisfied. These are genuine constraint identities; they do not uniquely determine the equations or their metric.

If the only independent edges are X,Y, then $Z=XYX^{-1}Y^{-1}$ and the circulation along this word is $c=D(a,b)$. Substituting gives the two-component curvature

$$
K(a,b)=-(Z-I)(a,b)+(\delta_X,\delta_Y)D(a,b).
$$

On the right the ordered pair of differences acts on the scalar D. This is a different model from the three-edge dynamics. One cannot simply impose the substitution on the evolving three-edge system without proving that the constraint is invariant. The formulas define a two-edge theory with its own energy.

## What the constraints do and do not buy

At $Z=1$ and $p>0$ use the orthonormal transverse directions $(-\bar\delta_Y,\bar\delta_X,0)/p$ and $(0,0,1)$. The remaining horizontal direction is the pure gradient. In this basis the extended curvature energy matrix is

$$
d_1^*d_1\big|_{\perp}=\begin{pmatrix} p^2&-p\\-p&1+p^2\end{pmatrix},
\qquad
\lambda_\pm=\frac{(\sqrt{1+4p^2}\pm 1)^2}{4}.
$$

The two-edge K annihilates gradients and has its only transverse eigenvalue of $K^*K$ equal to $p^4$. Frequencies in the continuous gauge models are $v\sqrt\lambda$. The three-edge model has one quadratic low branch and one finite gap. Its determinant $p^4$ and nonvanishing limiting trace explain the quadratic branch. Uniformly positive, bounded local energy weights preserve these singular-value orders by comparison of norms. See [Müller, Peloso and Ricci on the Heisenberg Hodge Laplacian](https://arxiv.org/abs/math/0508543) for related continuum analysis. This discrete calculation uses the stated word operators directly.

**A stronger two-edge obstruction.** Take any fixed finite list of translation-covariant, finite-support linear measurements of a,b that vanish on all gradients of vertex functions on the infinite group. Each row is a finite weighted edge chain with zero boundary, by testing vertex delta functions. Such a chain is a linear combination of closed paths, by subtracting a fundamental cycle for each edge outside a spanning forest of its finite support. The group presentation after eliminating Z has relators XZ=ZX and YZ=ZY with Z replaced by the commutator. Every identity word is a product of conjugates of these relators and their inverses in the free group. Additive integration makes conjugating paths cancel, leaving a finite sum of translated signed relator circulations. Hence any such measurement is a finite shift combination of rows of K. On the ordinary characters its symbol is $O(p^2)$, and a sum of squares with bounded weights is $O(p^4)$. With a uniformly nonsingular kinetic energy on the transverse sector this excludes a linear-frequency mode for this entire class of curvature energies. The argument concerns fixed local stencils. Finite-torus wrapping cycles, nonlocal inverse derivatives, singular kinetic weights, additional variables and first-order terms outside this action are not covered. The order change has an analogue in the [Rumin complex on contact groups](https://www.degruyterbrill.com/document/doi/10.1515/agms-2024-0002/html). We do not identify this discrete operator with that continuum complex.

## Matched cubic positive control

Keep three potentials, the same incidence convention, time integrator and speed. Make X,Y,Z independent commuting shifts, replace D with $D_0(a,b)=-\delta_Y a+\delta_X b$ and remove the subtraction of c from the first face. The second and third faces and the Bianchi operator use the same formulas with $D_0$ in place of D. All three faces are now ordinary square circulations. For $\xi=(\delta_X,\delta_Y,\delta_Z)^T$,

$$
d_1^*d_1=\|\xi\|^2 I-\xi\xi^* .
$$

There is one gradient and two transverse modes at every nonzero momentum. At $k_z=0$ their frequencies are both $p/2$. Using a staggered step h gives $2\sin(\omega h/2)/h=v\sqrt\lambda$. Thus the low-frequency classification survives time discretization. This is the expected source-free lattice Maxwell benchmark with a divergence-preserving Yee-type update, consistent with [this treatment of Gauss constraints](https://sites.science.oregonstate.edu/~gibsonn/Papers/TR/GibsonTR13.pdf). The control does not presume that physical space was already cubic in the original system.

## Independent finite checks

Reduce each coordinate modulo n, giving $M=n^3$ sites. The exact ranks can also be predicted before constructing any matrix. In a nontrivial central eigenspace $\delta_Z$ is invertible. Then $d_1(a,b,c)=0$ forces $(a,b,c)=d_0(\delta_Z^{-1}c)$ by its last two components. For K the same proof works with $c=D(a,b)$. In the trivial central sector all nonconstant ordinary modes have the ranks computed above. At the constant mode the extended Heisenberg curvature still maps c to −c, while K and the cubic curvature vanish. Counting one oscillatory electric-magnetic pair per nonzero singular value gives ranks $2M-1$, $M-1$ and $2M-2$, respectively.

The script directly injects every basis edge at every site and eliminates the resulting integer columns modulo 65,521. The modular rank lower bound matches the analytic upper bound in every case. No spectral decomposition is needed in this test.

|Sites|Scalar nonconstant modes|Two-edge K rank|Extended Heisenberg rank|Cubic Maxwell rank|
|---:|---:|---:|---:|---:|
|27|26|26|53|52|
|64|63|63|127|126|
|125|124|124|249|248|
|343|342|342|685|684|

For numerical dynamics, choose integer seed fields and initialize $E=d_1^* B_0$, $B=d_1 A_0$. Use 128 staggered steps with $h=1/2$ followed by their inverses. The maximum absolute residual across both geometries and four sizes was below $4.1\times10^{-14}$ for either constraint and below $2.5\times10^{-14}$ after reversal. The scalar recurrence run with its specified unit step had relative energy drift below $2.4\times10^{-15}$. These check numerical implementation. By contrast the naive square curl on the same random gradients gave maximum magnitude 7 or 8 on Heisenberg, zero on cubic. All seeds and exact values are recorded in the script or results.

A separate two-dimensional Gram calculation evaluates $k=(2\pi/n,4\pi/n,0)$. These are symbol samples without allocating a large real-space grid. At n=2048, $p\approx0.00686016$.

|Model|First frequency|Second frequency|
|---|---:|---:|
|Specified scalar, per unit step|0.00343008|absent|
|Two-edge gauge, continuous|0.00002353|absent|
|Extended Heisenberg gauge, continuous|0.00002353|0.50002353|
|Cubic Maxwell, continuous|0.00343008|0.00343008|

A decisive future test would independently prepare two transverse inputs at each of several small, fixed ordinary momenta, recover the rank and poles of the linear response and verify the two divergence constraints. Two independent polarizations at the same positive-frequency pole dispersing with the same nonzero linear slope would contradict the scalar reading and the stated two-edge class, and would challenge the extended word action. A single scalar speed close to a light speed is insufficient evidence. A Maxwell system on a non-Euclidean background can itself have nonstandard dispersion, so this comparison specifically tests the emergence of the ordinary flat-space vacuum at long wavelengths.

Run `python3 maxwell.py` here to regenerate `results.json`. Only the Python standard library is required. No hardware data or physical measurements are claimed.


# Which energy advances the clock?

The scalar model has a positive semidefinite conserved energy involving only nearby sites. With the canonical phase-space convention below, a different quadratic generates the exact discrete update through a continuous Hamiltonian flow. They agree to leading order at low frequencies. The tick supplies a map. To assign physical energies one must also choose a clock, a symplectic normalization and a prescription for evolution between ticks.

## One operator ties together diffusion, waves and energy

Let \(L=4I-\mathrm{Adj}\) on the two-generator Heisenberg group with both inverse steps, or on a finite quotient with steps counted with multiplicity. For real fields use the counting inner product, and take a positive duration \(\Delta\) per tick. Define
\[
C=I-L/8,\qquad B=(I-C^2)/\Delta^2.
\]
The recurrence is \(u_{j+1}=2Cu_j-u_{j-1}\). The self-adjoint contraction \(C\) has spectrum in \([0,1]\). It is precisely the lazy walk that stays with probability one half and uses each directed generator with probability one eighth.

The initial conditions \(u_0=f, u_1=Cf\) give \(u_j=T_j(C)f\), where \(T_j(\cos\theta)=\cos(j\theta)\). If \(r_j=\langle\delta_e,T_j(C)\delta_e\rangle\) is the local displacement echo and \(p_n=\langle\delta_e,C^n\delta_e\rangle\) is the return probability, then
\[
p_n=2^{-n}\sum_{a=0}^n {n\choose a} r_{|n-2a|}.
\]
This follows by expanding \(\cos^n\theta\). The reverse relation follows from the polynomial \(T_n\). Thus ideal return probabilities at all times and ideal local echoes encode the same local spectral measure. Converting noisy moments to high-degree polynomials can be unstable. Global reconstruction of the group does not follow.

## Exact conservation and canonical phase space

Put \(q=u_j\) and \(p=(u_{j+1}-u_{j-1})/(2\Delta)=(Cq-u_{j-1})/\Delta\). Adopt the canonical form \(\Omega((q,p),(v,w))=\langle q,w\rangle-\langle p,v\rangle\). This choice fixes unit mass per site. The update is
\[
U=\begin{pmatrix}C&\Delta I\\-\Delta B&C\end{pmatrix}.
\]
The identities \(C^2+\Delta^2 B=I\), \(CB=BC\) and self-adjointness directly give \(U^T J U=J\), where \(J=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)\). The exact invariant is
\[
E=\frac12(\|p\|^2+\langle q,Bq\rangle)
=\frac{1}{\Delta^2}\left(\frac{\|u_j-u_{j-1}\|^2}{2}
+\frac{\langle u_{j-1},Lu_j\rangle}{8}\right).
\]
Expand the first expression using the centered momentum to obtain the second. Conservation follows by substituting \(U\). Positivity also has a local proof. Since \(C^2\) is symmetric stochastic,
\[
\tfrac12\langle q,Bq\rangle=\frac1{4\Delta^2}\sum_{x,y}C^2(x,y)(q_x-q_y)^2 .
\]
Only sites at most two steps apart occur. On a connected finite quotient only a constant displacement at rest has zero energy.

## The principal generator

At spectral value \(C=\cos\theta\), \(0\le\theta\le\pi/2\), write \(b=\sin\theta/\Delta\). For \(b>0\), in coordinates \((bq,p)\) the map rotates clockwise by \(\theta\). Hamilton's equations for \(E\) alone give \(\dot q=p,\ \dot p=-b^2 q\), a rotation by \(\sin\theta\) in one tick. For example, at \(\theta=\pi/2\), starting from \((q,p)=(1,0)\), the lattice gives \(q'=0\) while the flow of \(E\) gives \(q'=\cos 1\).

Set
\[
R(C)=\frac{\arccos C}{\sqrt{I-C^2}},\qquad R(1)=1,\qquad
\mathcal H_0=\tfrac12\big(\langle p,Rp\rangle+\langle q,RBq\rangle\big).
\]
Functional calculus uses the continuous extension at one. Hamilton's equations are \(\dot q=Rp,\ \dot p=-RBq\). Thus
\[
\Delta^{-1}\log_{\mathrm{principal}} U
=J\,\mathrm{Hess}\,\mathcal H_0
=\begin{pmatrix}0&R\\-RB&0\end{pmatrix}.
\]
Indeed the modal angular increment is \(Rb\Delta=\theta\) and the logarithm has imaginary parts in the principal range. At \(\theta=0\) the map is the shear \((q,p)\mapsto(q+\Delta p,p)\). Its nilpotent part squares to zero and its generator is free motion with energy \(p^2/2\). A constant velocity at zero frequency can give linear growth of displacement even while energy stays constant. On the infinite group a nonzero constant field is outside counting \(\ell^2\).

Every nonzero modal energy can be reweighted by a positive frequency-dependent factor without breaking conservation. The principal factor satisfies \(1\le R\le\pi/2\), with \(R=1+\theta^2/6+O(\theta^4)\). The two forms are uniformly comparable and approach each other in relative error on a shrinking low-frequency band. For the homogeneous scaling \(\Delta=h\), multiply both the symplectic form and the energy by the cell volume \(h^4\). On smooth compact sampled displacement and momentum, both energies then converge to
\[
\frac12\int\left(p^2+\frac{(Xq)^2+(Yq)^2}{4}\right)dx\,dy\,dz .
\]
Indeed \(B=L/(4h^2)-L^2/(64h^2)\), and \(Lq=O(h^2)\) in the weighted norm by the shift expansion. The same bound holds for \(Lp\). The continuous ratio \((R(C)-I)/(I-C)\) is bounded, so the extra position contribution is bounded by a constant times \(\|Lq\|_{2,h}^2/h^2\) and the momentum correction also vanishes.

## Locality and ambiguity between ticks

Although the tick and \(E\) have finite range, the principal generator has arbitrarily long couplings on the infinite group. To quantify them, put \(D=(I-C)/2\). Integrating an elementary rational function and expanding the geometric series yields
\[
R=\int_0^1 [I-D(1-s^2)]^{-1}\,ds
=\sum_{n\ge0} D^n\int_0^1(1-s^2)^n\,ds.
\]
Since \(\|D\|\le1/2\), truncation at degree \(N\) has range at most \(N\) and norm error at most \(2^{-N}\) for \(R\). On the infinite group this approximation cannot terminate exactly. In fact a stronger obstruction holds.

### No autonomous finite-range linear interpolation on the same two fields

Suppose a real time-independent linear generator \(A\) commutes with all left translations and has finite spatial range on the infinite group. Such an operator is a two-by-two matrix of finite convolution kernels. If \(e^{\Delta A}=U\), evaluating kernels on the characters \(X=z=e^{ik},Y=1\) would yield a two-by-two Laurent-polynomial matrix \(A(z)\) with
\[
e^{\Delta A(z)}=U(z),\qquad \det U(z)=1,\qquad
\tfrac12\operatorname{tr} U(z)=\frac34+\frac{z+z^{-1}}8.
\]
Evaluation passes through the exponential because its series converges in absolute convolution norm. Equality as operators implies equality of the kernels by testing on a point mass.

On the unit circle, \(\Delta\operatorname{tr} A(z)\) lies in \(2\pi i\mathbb Z\) by the determinant identity. It is continuous and real at one, hence zero throughout. By the Cayley–Hamilton identity \(A(z)^2=-\det A(z)I\). It follows that
\[
\cos\!\left(\Delta\sqrt{\det A(z)}\right)
=\frac34+\frac{z+z^{-1}}8.
\]
The left side is an entire power series in the determinant. Equality extends from the unit circle to the punctured complex plane. A constant determinant fails immediately. A nonconstant Laurent polynomial has a pole at zero or infinity. Approaching that pole along a ray where the leading term is negative real, the imaginary part of its square root grows like a positive power of inverse distance in a local coordinate. The cosine grows exponentially along that ray whereas the right side has only a simple pole. This contradiction excludes every such generator, including any alternative logarithm branch.

### A finite number of extra linear fields

The same obstruction persists under a specified hidden-state extension. Assume finitely many real components per site, an autonomous translation-invariant finite-range linear generator, and fixed linear initialization and readout respecting characters, for instance finite convolutions. Require agreement for every integer tick and every visible initial condition. On each character the resulting matrices must satisfy
\[
P(z)e^{n\Delta A(z)}Q(z)=U(z)^n\quad (n\ge 0).
\]
This is stronger than matching a single sample after each external reset.

Let \(\mu(z)\) be a root of \(\mu+\mu^{-1}=2C(z)\), where \(C(z)=3/4+(z+z^{-1})/8\). Cayley–Hamilton applied to \(e^{\Delta A(z)}\), followed by compression with \(P,Q\), gives an annihilating polynomial for \(U(z)\). Therefore \(\mu(z)\) is an eigenvalue of \(e^{\Delta A(z)}\). On a small complex disk around a generic point of the unit circle choose analytic branches of \(\mu\) and \(\log\mu\). For every point on the arc at least one integer \(k\) satisfies
\[
\det\!\left[(\log\mu(z)+2\pi i k)I-\Delta A(z)\right]=0.
\]
At least one fixed \(k\) makes this identity hold on the disk. Otherwise the countable union of discrete zero sets would fail to cover the arc.

Continue this identity along a path avoiding zero and the finite set of zeros of \(C(z)^2-1\), out to a sufficiently large circle. Neither root ever vanishes along the path. Near infinity the two roots are asymptotic to \(z/4\) and \(4/z\), so one turn around that circle returns each root to itself and changes its logarithm by \(\pm2\pi i\). Repeated turns force infinitely many distinct eigenvalues of the same fixed finite matrix at the starting point on the large circle. This is impossible. This argument also blocks a differentiable nonlinear extension **if** linearization at a common homogeneous equilibrium gives the stated assumptions. A running internal clock need not be such an equilibrium.

### What restores locality

A time-dependent, externally sequenced local Hamiltonian works exactly. With \(K=L/(4\Delta^2)\), apply the three shears in order
\[
p\gets p-\tfrac{\Delta}{2}Kq,\qquad
q\gets q+\Delta p,\qquad
p\gets p-\tfrac{\Delta}{2}Kq.
\]
The resulting matrix is \(U\) since \(C=I-\Delta^2 K/2\) and \(B=K(I-\Delta^2 K/4)\). Each shear is the flow of the potential or kinetic energy separately. To fit a duration \(\Delta\), double their respective Hamiltonians for durations \(\Delta/4,\Delta/2,\Delta/4\). The external order of these operations is extra structure. The obstruction assumes infinite space, finitely many components per site, translation symmetry, finite range and a continuous *autonomous* linear flow with the stated readout. It leaves the local discrete map intact.

### Branches and units

On any positive oscillator mode one can replace \(\theta\) by \(\theta+2\pi k\), \(k\) integer, in the numerator of the weight. This leaves each integer tick unchanged, even for \(k=1\) with positive energy, and reverses both coordinates relative to the principal trajectory at half a tick for odd \(k\). Such alternatives exist on finite quotients, or on spectral bands separated from zero. A common nonzero branch extending all the way down to zero would give an unbounded weight. Requiring a continuous spectral weight connected to free motion removes these extra windings on a connected angle interval containing zero.

Changing \(\Delta\) at fixed recurrence leaves the recorded sequence unchanged. Angular frequencies scale as \(\theta/\Delta\). For fixed consecutive displacements the centered momentum scales as \(1/\Delta\), and both quadratic energies as \(1/\Delta^2\). Multiplying the symplectic form and the Hamiltonian by the same mass factor also preserves the flow. The model supplies no absolute energy unit, quantum of action, gravitational coupling or explanation for the existence of a clock. Its classical generator specifies how chosen canonical fields change with an assumed continuous time parameter.

## Reproducible checks

Run `python3 energy.py` in this directory to write `energy.json`. Only the standard library is needed.

* On the full 125-site group of upper unitriangular triples modulo five, exact rational arithmetic preserved \(E=21111/8\) and a two-solution symplectic pairing of 1236 for 96 steps. Each step also agreed exactly with the three scheduled shears. This quotient reduces all three coordinates. It differs from imposing a period on the center alone.
* The walk and the independently iterated wave satisfied the return identity exactly at all 97 ticks from zero through 96.
* Across 257 angles at tick durations \(1/4,1,4\), including the free shear, the largest matrix-entry error for the principal and tested extra-turn flows at integer time was \(3.19\times10^{-13}\) or less. The largest error using the unweighted energy as generator exceeded 0.63. At half a tick the two branch choices differed by almost 2 in a diagonal entry.
* The degree-24 approximation to \(R\) had maximum sampled error \(1.03\times10^{-8}\) or less, consistent with the analytic uniform bound \(2^{-24}\).


# Can one scalar wave hold a particle together?

The test asks whether a localized packet can persist in a homogeneous linear medium. It separates persistence near a fixed site, exact translation of a shape, and finite-time concentration along an arbitrary trajectory. Even a positive result for localization alone would leave particle interactions, inertial mass, and quantization unexplained.

Use $H=\mathbb Z^3$ with $(x,y,z)(a,b,c)=(x+a,y+b,z+c+xb)$ and the four right steps $X^{\pm1},Y^{\pm1}$ along the first two axes. With $A$ the adjacency operator and $L=4I-A$, set
$$
u_{t+1}+u_{t-1}=2(I-L_V/8)u_t,\qquad
L_V=L+V|\delta_e\rangle\langle\delta_e|.
$$
The free test takes $V=0$. The positive control $V=9$ explicitly marks the identity site. Counting measure and the four unitary shifts give $0\le L\le8I$.

## Infinite-volume exclusion of pinned packets

**Claim.** The free $L$ has no square-summable eigenvector. Partial Fourier transform in $y,z$ gives operators on the $x$ line
$$
(J_{k,l}a)_x=(4-2\cos(k+xl))a_x-a_{x+1}-a_{x-1}.
$$
For each fixed $l$ and energy $E$, the projection onto the $E$ eigenspace has rank at most two, since two consecutive values determine an entire solution. Moving the $x$ origin by one shifts $k$ by $l$. Thus the normalized $k$-average of the projection's diagonal has the same value at every $x$. Summing any finite number of these equal nonnegative averages gives at most two. They must vanish. Hence for almost every $k$ the projection vanishes on every basis vector. Integration in $l$ proves the claim. This argument allows $E$ to depend on $l$ alone.

**Consequence.** For every nonzero free trajectory bounded in $\ell^2(H)$ for $t\ge0$, the time-averaged squared amplitude in *every fixed finite set* tends to zero. To see this, set $\Omega=\arccos(I-L/8)$ and write
$$
u_t=\cos(t\Omega)u_0+\sin(t\Omega)v,\qquad
v=(\sin\Omega)^{-1}(u_1-\cos\Omega\,u_0).
$$
Initially use this formula on spectral windows $\Omega\ge\epsilon>0$. The time average of $\|\sin(t\Omega)v\|^2$ there tends to half the restricted squared norm of $v$. Boundedness of $u_t$ gives a bound independent of $\epsilon$, so $v$ exists in $\ell^2$ since zero is no eigenfrequency. Each site amplitude is now a Fourier coefficient of a finite atomless measure on the circle. In its squared modulus the Cesàro kernel $T^{-1}\sum_{t=0}^{T-1}e^{it(\theta-\phi)}$ tends to zero off the diagonal and is bounded by one. The product measure gives the diagonal zero mass. This proves the local claim. The global time average of $\|u_t\|^2$ tends to $(\|u_0\|^2+\|v\|^2)/2>0$ by the same trigonometric averaging. Consequently no fixed ball can retain a uniformly positive fraction for all late times. This excludes periodic localized oscillations as well. It permits intermittent returns.

## Motion

Let $\tau_g$ denote left translation, a symmetry of the right-step dynamics. An exact traveler obeys $u_{t+T}=\tau_g u_t$ for an integer $T>0$.

* For two compactly supported initial frames this is impossible except for zero. Choose the frame attaining the largest occupied $x=M$ across the pair, and evolve away from the other frame, using reversibility if necessary. After $j$ steps the outer plane $x=M+j$ contains exactly the original outer plane multiplied by $4^{-j}$ and shifted in $x$. Only the incoming horizontal neighbor can reach that plane. Translation after $T$ steps would preserve the outer plane norm.
* For any square-summable frames and central $g=(0,0,c)$, the recurrence gives $\cos(T\Omega)u_t=(\tau_g+\tau_{g^{-1}})u_t/2$. For each $l$, this forces the fiber spectral support into the finite root set of $\cos(T\arccos(1-E/8))=\cos(cl)$, a polynomial equation in $E$. The fixed-$l$ argument above rules out every such root.

**Stronger result using a spectral theorem.** For any $g\in H$, any $T\ge1$, and any fixed finite set $F$, a bounded free trajectory satisfies
$$
\lim_{N\to\infty}\frac1N\sum_{n=0}^{N-1}\sum_{p\in g^nF}|u_{nT+r}(p)|^2=0
$$
for every fixed offset $r$. Thus even packets with infinite square-summable tails cannot maintain a core moving by repeated translations, including bounded deviations from that path. In particular no nonzero square-summable exact traveler exists.

To prove this, use the two unitary operators $W_\pm=\tau_g^{-1}\exp(\pm i T\Omega)$. For fixed $l$ after Fourier transform in $z$, translations commute with the wave operators. For central $g$, translation is scalar on that fiber. Since the phase map has finite level sets, the fixed-$l$ absence of point spectrum above excludes eigenvectors of either $W_\pm$.

For noncentral $g$ there is an additional ingredient. For irrational $l/(2\pi)$, $4I-J_{k,l}$ is the critical almost Mathieu operator. Its spectrum is independent of $k$ by dense phase shifts and operator-norm continuity. It has Lebesgue measure zero by [Avila and Krikorian](https://arxiv.org/abs/math/0306382), also proved in [Jitomirskaya and Krasovsky](https://arxiv.org/abs/1909.04429). Hence the entire fixed-$l$ wave phase spectrum lies on a null subset of the circle, since $E\mapsto \exp(\pm iT\arccos(1-E/8))$ is Lipschitz on each $[1/m,8]$ and the endpoint adds just one point. Meanwhile $\tau_g$ on this fiber shifts $(x,y)$ by a nonzero vector with unimodular weights. Along each infinite orbit a diagonal phase change removes the weights, leaving a bilateral shift with absolutely continuous spectrum. If $W_\pm a=\xi a$, the commuting unitaries $\exp(\pm iT\Omega)$ and $\xi\tau_g$ agree on $a$ and therefore have identical spectral measures there by equality of all moments. Singularity and absolute continuity force $a=0$. Rational frequencies form a null set, so neither $W_\pm$ has point spectrum on the full group.

In the translated frame the cosine and sine solution is a sum of powers $W_\pm^n$ acting on fixed data. Apply the atomless time-average argument separately to each part. This proves the result. Arbitrary accelerating or irregular moving centers remain open here. The simulation below tracks even a freely chosen center over a finite horizon.

## Positive control with provable stability

In the splitting into the origin and its complement,
$$
L_9=\begin{pmatrix}13&-b^*\\-b&D\end{pmatrix},
\qquad 0\le D\le8I,\quad \|b\|=2,
$$
where $b$ indicates the four neighbors. Above 8 the Schur complement gives the single eigenvalue
$$
\lambda=13+\langle b,(\lambda-D)^{-1}b\rangle,\qquad 13<\lambda\le13.8.
$$
The right side decreases and is bounded by $13+4/(\lambda-8)$. The normalized mode $a$ has complement $-(\lambda-D)^{-1}b\,a_e$, so $|a_e|^2\ge25/29$. Expanding the resolvent in powers of $D/\lambda$ bounds the norm beyond word radius $R$ by $2|a_e|(8/\lambda)^R/(\lambda-8)$, since $D^j b$ reaches at most radius $j+1$. The mode oscillates as $\cos(t\arccos(1-\lambda/8))a$. Its frequency is real since $\lambda<16$. For the zero-centered-velocity initialization $u_1=(I-L_9/8)u_0$, every $\ell^2$ seed perturbation stays bounded by its initial norm at all times, by the cosine formula. This is neutral stability. The defect supplies the trapping site externally and the dynamics provides no attraction to the mode.

## Reproducible comparison

Run **python3 particle.py** in this directory with Python 3.10+ and clang++ supporting C++17. It builds particle.cpp in a temporary directory and writes particle.json. Breadth-first enumeration reaches word radius 50. Initial data are $u_0=\delta_e+\eta\delta_X$, $u_1=(I-L_V/8)u_0$. Through tick 48 support stays inside radius 49, leaving one more layer for all candidate ball centers. No periodic identification or reflecting boundary enters the data.

Use the two-frame density $\rho_t(p)\propto |u_t(p)|^2+|u_{t-1}(p)|^2$ normalized to sum to one. This measures displacement concentration across oscillatory zeros. Energy conservation is checked separately. The best ball maximizes the radius-one sum independently at each tick. Participation is $1/\sum_p\rho_t(p)^2$. Entries are arithmetic means over ticks 33 through 48.

| $V$ | $\eta$ | Origin ball | Best ball | Peak site | Participation |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1.115% | 1.511% | 0.850% | 1305.76 |
| 0 | 0.1 | 1.102% | 1.485% | 0.855% | 1338.41 |
| 9 | 0 | 93.301% | 93.301% | 88.945% | 1.269 |
| 9 | 0.1 | 89.440% | 89.440% | 85.238% | 1.393 |

The invariant $\|u_t-u_{t-1}\|^2/2+\langle L_Vu_t,u_{t-1}\rangle/8$ follows by pairing the recurrence with $u_{t+1}-u_{t-1}$. Maximum relative drift was below $1.6\times10^{-12}$. A separate Python dictionary update verifies the center and peak for ticks 1 through 12 in all runs. After 36 normalized applications of $L_9$ to $\delta_e$, evaluating the full residual through radius 37 gives a Rayleigh quotient 13.43910116025, residual norm $4.18\times10^{-10}$ or less, center weight 0.952365, and angular frequency 2.318406 radians per tick. These are floating-point diagnostics. The infinite-volume existence and exclusion proofs above do not depend on measured thresholds.


# Test 5. Static response and backreaction

**Verdict.** With the canonical symmetric walk, long-distance scalar response on the free two-generator class-two Cayley graph has the scaling of four spatial diffusion dimensions. The bare generator dynamics has zero response of its geometry to an appended passive scalar source. These are two distinct failures of a proposed route to three-dimensional Newtonian gravity. Neither result excludes other dynamical models on the same group.

## Probe and prediction

Use the group normal form $Y^y X^x [X,Y]^z$, with $[X,Y]=XYX^{-1}Y^{-1}$. Right multiplication by $X^{\pm1}$ changes x by ±1. Right multiplication by $Y^{\pm1}$ changes $(y,z)$ by $(\pm1,\pm x)$. These exponents implement equality and adjacency. No embedding or Euclidean metric enters the walk. Radius r is shortest word length. In particular $X^r$ is at radius r by projection onto the X exponent.

Ball volume is of order $r^4$. Indeed $|x|,|y|\le r$ and $|z|\le r^2$ give an upper bound. Take $s=\lfloor r/10\rfloor$, choose x and y up to s in absolute value, and realize every $0\le z<s^2$ as $z=su+v$ with $0\le u,v<s$. The product $[X^s,Y^u][X,Y^v]$ costs at most $6s+2$ letters. This gives a matching lower bound. A nearest-neighbor signal can reach this ball *by* r steps if all directions are available. This spatial volume excludes repeated counting over ticks. A diffusing particle typically samples a smaller radius of order $\sqrt{t}$.

As a favorable test, append a massless scalar potential sourced at the identity e. Write P for uniform generator averaging and choose

$$
(I-P)G=\delta_e,\qquad G(g)=\sum_{t\ge0} P^t(e,g).
$$

This law is an extra hypothesis. The lazy walk $(I+P)/2$ removes parity and its Green kernel is twice G by binomial expansion. For symmetric finite-range generating walks with holding on polynomial-growth groups, [Hebisch and Saloff-Coste, Gaussian Estimates for Markov Chains and Random Walks on Groups](https://pi.math.cornell.edu/~lsc/papers/gauss-aop.pdf) give two-sided Gaussian estimates. Up to constants the bounds have form $t^{-D/2}\exp(-c r^2/t)$ on the reachable range, with possibly different c. Summing the upper bound over time and the lower one over $r^2\le t\le 2r^2$ yields $G(g)\asymp r^{2-D}$ for $D>2$. Thus potential exponents 2 and 1 are predicted here and on the cubic lattice respectively. A smooth power profile suggests a gradient exponent one larger. Two-sided bounds alone do not prove a pointwise derivative asymptotic. We test this separately on the X axis.

## Calculations

All entries are deterministic. Fits are ordinary least-squares slopes in log coordinates.

|Diagnostic|Heisenberg|Cubic lattice|
|---|---:|---:|
|Reachable ball at radius 32|446,969|45,825|
|Volume slope, r=12…32|3.99818|2.91887|
|Spectral dimension from −2 times return slope, even t=64…256|3.99641|2.98845|
|Return probability at t=256|0.00003049|0.00016062|
|Potential decay exponent, r=8…24|2.01724|1.05223|
|Gradient decay exponent, same r at r+1/2|3.04125|2.00982|
|Potential at r=8 and 16|0.010191, 0.002495|0.058427, 0.028365|

The measured gradient is $G(X^r)-G(X^{r+1})$. Its exponent near three contrasts with the inverse-square force recovered by the cubic positive control. No spherical symmetry is presumed. A central word $[X,Y]^z$ has radius of order $\sqrt{|z|}$, so fitting against raw z changes the apparent exponent.

**Checks.** Breadth-first search enumerates balls to depth 32. Explicit path counts through t=12 verify the Fourier walk solver to absolute error below $10^{-11}$. To avoid truncation of the static tail we separately solve a tridiagonal system. After Fourier transformation in y,z with frequencies u,v, the Heisenberg walk has neighbors at $x\pm1$ and diagonal term $2\cos(u+xv)$, all divided by four. The cubic control replaces that diagonal with $2\cos u+2\cos v$ and divides by six. Elimination from both ends gives the static solution for each frequency pair. Inverse transformation at y=z=0 averages the results.

The domain has absorbing endpoints at $x=\pm(L+1)$ and periods Y,Z. For static calculations the Heisenberg triples (L,Y,Z) were (96,256,4096) and (192,512,16384). The cubic control used Z=Y. Coarse potential and gradient exponents were 2.02155 and 3.03899 versus 1.10969 and 2.00162 on the cubic graph. The cubic potential shows appreciable boundary bias. On fine domains the infinite-volume origin identity $G(e)-G(X)=1$ holds to within $10^{-6}$. Heat runs used (64,64,512) and (80,128,1024), with Z=Y for the cubic control. Spectral dimension changed by less than $10^{-6}$. Infinite-volume potential order is supported separately by the theorem above.

## Does matter change the geometry?

Attach source strength A and take $φ_A=AG$. The original generator action and adjacency do not contain A or φ. Distances, transition probabilities and reachability are identical for every A. The fastest X-directed signal from $X^{-12}$ to $X^{12}$ takes 24 unit steps. This is an exact structural obstruction for the specified update rule.

For a sensitivity control, replace the time cost to leave g by $1+λφ_A(g)$ and constrain the probe to the same path. For A=0,1,2,4, the accumulated times with λ=0 remain 24. With λ=0.5 they are 24, 25.80053, 27.60107 and 31.20214. This inserts a detectable clock change by hand. The constrained path need not be fastest with the new weights. There is no self-consistent stress-energy equation, dynamical curvature, universality of coupling, or derivation of general relativity. Even a successful static inverse-square test would establish none of these.

Run `python3 gravity.py` here. It compiles green.cpp in a temporary directory with clang++ or the compiler named by CXX, then writes gravity.json. Requires Python 3.10+ and a C++17 compiler.


# Does a local source bend the causal relationships?

**Two separate questions.** Does an energy tag affect who can signal whom? Does the geometry inferred from travel times change its local curvature? The bare group dynamics answers no to both. A prescribed local delay law gives positive responses on both tests, even with the same adjacency. This distinguishes a measurement protocol from a theory explaining the source law.

## Intervention and clocks

Take the same four-generator graph, a marked source s, and a nonnegative amplitude A. The scalar profile is $U(v)=A\max(4-d_0(s,v),0)$, with $d_0$ the unweighted shortest word length. This compact profile is a deliberately prescribed response to a localized energy tag. Its shape is independent of the static Poisson probe in the preceding experiment. For each undirected edge choose the positive signal travel time

$$
w(u,v)=c[10+g(U(u)+U(v))].
$$

The uncoupled graph uses g=0. The sensitivity control uses g=1. Parameter c rescales every duration. Define $d_w$ by minimizing total travel time over all paths, including detours. Let τ be the travel time of the remote reference edge from $X^8$ to $X^9$, which equals 10c in each run. We use a common time standard and allow waiting. This extra timing structure is stated explicitly because the group relations alone prescribe no local clock rates.

**Order test.** Take discrete events $(v,j)$ at integer ticks indexed by j. Put $(u,i)\preceq(v,j)$ if $d_w(u,v)\le (j-i)τ$. Positivity and the triangle inequality make this a partial order. Count events in the inclusive interval from $(s,0)$ to $(s,9)$. Once events and endpoints have been selected, cardinality uses only the partial order. Its construction, however, specifies synchronized event sampling. As an additional observable use continuous time and count vertices on the midpoint slice satisfying $2d_w(s,v)\le9τ$. Integrating the continuous diamond's slice counts gives $\sum_v\max(9-2d_w(s,v)/τ,0)$. This latter measure uses elapsed time and the vertex counting measure. Shrinkage of an interval alone is not a curvature invariant.

**Metric test.** At each vertex use half the probe mass at the vertex and one eighth at each of its four neighbors. For edge xy, calculate [Ollivier coarse Ricci curvature](https://arxiv.org/abs/math/0701886)

$$
κ_w(x,y)=1-W_{1,d_w}(μ_x,μ_y)/d_w(x,y).
$$

This compares the minimal work to move neighboring probability clouds to the distance between their centers. The kernel is held fixed so only the metric changes. It is a metric-and-kernel statistic, not a Lorentzian Ricci tensor. The bare Cayley graph already has negative curvature by this diagnostic. Use the change relative to the no-source graph rather than interpreting the baseline itself as gravity.

## Exact finite results

|Coupling g|A|Interval events|Midpoint vertices|Integrated volume|Source-edge κ|Source-edge change|Remote κ|
|---|---:|---:|---:|---:|---:|---:|---:|
|0|0, 1 or 2|422|135|287|−1/2|0|−1/2|
|1|0|422|135|287|−1/2|0|−1/2|
|1|1|58|53|62.6|−31/68|+3/68|−1/2|
|1|2|26|17|28.2|−7/16|+1/16|−1/2|

For a specific change in order, $(s,0)$ can influence $(X^4,4)$ in the bare graph but cannot in either nonzero coupled case. A path to radius four must cross every radial layer at least once. Its minimum travel time is $c(40+16gA)$, attained by four X steps. The response is spatially inhomogeneous. At g=A=1, curvature on the edge from radius four to five is −41/80, slightly more negative than the bare value. This directly counters a uniform interpretation of the positive central change.

**Validation.** Dijkstra searches on a radius-18 ball check that no settled vertex reaches the artificial boundary, so the tested distances do not depend on exterior truncation. Each measure is eight equal atoms, counting repetitions. A minimizing coupling can be chosen as a permutation of atoms by integrality of the assignment problem. Python computes the minimum by subset dynamic programming, checks all 8! permutations at the central edge, and uses integer distances and rational costs. Relabeling all vertices by a fixed random permutation and reversing neighbor lists leaves every result unchanged. Repeating with c=3 gives the same values when the reference clock rescales too. A uniform speed change measured against an independent fixed clock could affect interval counts. Curvature ratios would remain unchanged.

**Scope.** The marked amplitude is external, with no conserved stress-energy, source dynamics or feedback from the geometry to the source. The control establishes a change in a specific causal order and optical metric when a coupling is supplied. It does not establish a gravitational field equation, a freely falling reference frame, or a unique recovery of a spacetime metric from causal precedence.

Run `python3 curvature.py` in the same directory as gravity.py. It writes curvature.json using only the Python standard library. The fixed probes are edges along one chosen generator, at base radii 0, 1, 2, 3, 4, 5 and 8.

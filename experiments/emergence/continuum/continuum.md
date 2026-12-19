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

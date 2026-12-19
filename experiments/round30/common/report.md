# Does one improved spatial operator restore clock and signal reciprocity?

At launch speed 0.8, improved spatial differences in both equations reduced the worst clock-rate disagreement at spacing 1/16 from 0.0024773 to 0.00001015. The discrepancy in a comparison of radar speeds at two frequencies fell from 0.0038614 to 0.00000637. Halving the finest two spacings reduced both improved errors by a factor close to 16. This is an engineered continuum approximation. The timing law still fails for sufficiently short waves.

## A positive spatial energy with a longer interaction range

Write $\Delta_h$ for the nearest-neighbor second difference. Apply the same axial operator to the clocks and signals,
$$
\mathcal L_h=\Delta_h-\frac{h^2}{12}\Delta_h^2 .
$$
The spatial contribution to twice the energy is
$$
\langle u,-\mathcal L_h u\rangle=\|D_+u\|^2+\frac{h^2}{12}\|\Delta_h u\|^2 .
$$
Both terms are nonnegative, under the usual discrete summation by parts. The stencil has weights $(-1,16,-30,16,-1)/(12h^2)$. Its range doubles, and the negative outer coefficient precludes an interpretation as independent positive spring energies on each edge. The energy proof concerns the spatial part. The nonlinear logarithmic potential remains unbounded below at sufficiently large amplitude. The signal's linear energy is positive apart from the spatially constant zero mode.

For q = hk the signed signal frequency satisfies
$$
h\omega=2\sin(q/2)\sqrt{1+\sin^2(q/2)/3}=q-q^5/180+O(q^7).
$$
The nearest-neighbor frequency has a cubic error. Removing that term also removes the leading spatial truncation error of the nonlinear clock. This does not require introducing a preferred velocity for one kind of disturbance. We supply the common operator in both laws.

## Moving clock and radar protocol

The clock is the isolated harmonic of the logarithmic Gaussian field from round 21, with $\alpha=0.1$, compact length 12, compact spacing $h^2$ and axial equation
$$
u_{tt}=\mathcal L_hu-(\omega_r^2-\alpha-\alpha\log |u|^2)u,\qquad
\omega_r^2=1+3\alpha+4\sin^2(\pi r h^2/12)/h^4 .
$$
The compact derivative stays nearest-neighbor at its own finer spacing. The transverse Gaussian profile is constrained. Launch the continuum boosted profile $\exp[-\alpha\gamma^2(x-v_0t)^2/2+i\omega_r\gamma(t-v_0x)]$ by its initial field and time derivative at $v_0=0$ and 0.8. For harmonics 0 and 3 we measure mean velocity v from charge-center displacement and relative phase rate R over eight units. We remove the measured spatial phase slope before averaging the complex phase about the charge center. Divide by the observed rate of the same resting harmonic. We then extend v and R as constant inertial apparatus parameters over the longer radar flights. Emission and detection are externally prepared.

The signal evolves by $f_{tt}=\mathcal L_h f$. We compare a resting frame to each moving clock row as in round 29. For a receiver receding at w = v or approaching at w = −v, generate a Gaussian spectrum in local frequency $\nu=(\omega(k)-kw)/R$ of width 0.018 on the increasing branch. We chose this narrower width so that even the mixed-stencil control admits both directions out to eight standard deviations. Integrate $\exp[i(kd-R\nu t)]$ against the Gaussian in ν and measure the intensity peak. This is exact Fourier evolution with numerical quadrature. Independent pulses avoid overlapping peaks. Gaussian tails can already be present before the nominal arrival. This is a peak-delay protocol.

Use zero carrier and separation 72 to set the radar distance and synchronization. From outward and return flight times f and b define $\rho=R(f+b)/144$ and $\delta=R(b-f)/144$. The moving coordinates are $X'=\rho(x-vt)$ and $T'=Rt+\delta(x-vt)$. The two frames report the other clock at relative rates R and $1/(R-\delta v)$. Their absolute difference is the clock discrepancy. It depends on synchronization.

At a held-out radar distance 180, use separation $180/\rho$ and local frequencies 0, 0.30 and 0.45. In each laboratory let C denote the inferred round-trip speed at a given frequency. Compare the ratio $C(\nu)/C(0)$ in the moving laboratory to the same ratio at rest by dividing one by the other and subtracting one. The magnitude of this double ratio is the spectral discrepancy. Only two elapsed times on one local clock enter each laboratory's ratio. Arbitrary constant synchronization offsets cancel.

## Controls

The maximum clock discrepancies across the two moving harmonics for h = 1/2, 1/4, 1/8 and 1/16 were 0.01862, 0.002389, 0.0001606 and 0.00001015 for the shared improved operator. The corresponding spectral discrepancies at 0.45 were 0.02054, 0.001589, 0.0001016 and 0.000006372. At 0.30 the final discrepancy was 0.000001274. The nearest-neighbor control gave 0.0024773 for clock reciprocity and 0.0038614 for the 0.45 spectral test on the finest grid.

With only signals improved, the final clock discrepancy was 0.0024803. With only clocks improved, the final 0.45 spectral discrepancy was 0.0039199. The latter control actually gave a smaller clock discrepancy than improving both. The mixed clock-rate errors can cancel against the synchronization convention. Testing a second observable prevents interpreting this cancellation as a more accurate common geometry.

## Short wavelengths, high frequencies and cost

Let $z=\sin^2(q/2)$. For the improved massless signal,
$$
v_g^2=\frac{(1-z)(1+2z/3)^2}{1+z/3}
=1-\frac{8z^2+4z^3}{9(1+z/3)} .
$$
The group speed never exceeds one. For a separable three-dimensional extension the squared speed is a weighted average of the three one-axis values with weights proportional to each axis's squared frequency. Along a body diagonal at $q_i=0.8\pi$, the speed is 0.43421 versus 0.30902 for nearest neighbors. At the zone corner it vanishes for both operators. At that corner the improved phase speed is 0.73511, well below unity. High-frequency agreement does not follow from low-frequency convergence. Maximum oscillation frequency increases by $\sqrt{4/3}$, reducing the explicit stability time step by the inverse factor when set by this spatial operator alone. A localized disturbance now affects sites two edges away already in its first acceleration. This statement concerns the coupling range, not a sharp causal front.

## Reproduction

Run python3 run.py with a C++17 compiler. The 34 clock runs use RK4 on [−36,36] with step h/32 for h at least 1/4 and h/16 on smaller spacings. Repeating the finest improved moving launches at h/32 changed rate ratios by less than $8.4\times10^{-10}$. Maximum absolute relative endpoint energy change was $1.31\times10^{-7}$ or less. The 60 radar configurations each require eight packet flights. We search times through 800 and refine the main peak by zeroing the intensity derivative. Doubling selected local spectral quadratures from 16 to 32 points per standard deviation changed the reported discrepancies by less than $10^{-11}$. These are numerical checks of the supplied equations. No laboratory measurement enters the results.

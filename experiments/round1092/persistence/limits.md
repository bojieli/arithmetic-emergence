# What a local detector cannot certify

The seven-sensor curvature test measures local spreading. A finite sensor history cannot, in general, decide whether the same object is absolutely stable or whether the experiment contains more energy far away. There is an explicit ambiguity even inside the homogeneous original Hamiltonian.

In the continuum, take smooth compactly supported launch data that generate a core, and let S be the union of all observation events, including steering and phase samples. Denote by K the union of their backward cones on the initial slice. The characteristic speed is one in the homogeneous model. Adding smooth Cauchy data supported outside K leaves every field evaluation in S exactly unchanged as long as both solutions exist. This statement includes an adaptive receiver. If two histories have agreed through the current decision, the next requested site is the same, and it lies in the same precomputed cone union. Induct over requests. The argument uses uniqueness and finite propagation for the semilinear wave equation. It applies to the continuum, with a strictly larger discrete stencil cone for the explicit solver.

A uniform internal displacement f changes no internal bond in vacuum because the 125 entries remain identical. In that exterior, f obeys the free scalar wave equation. Choose a smooth radial function F supported on a positive interval sufficiently far outside K. The shell

    f(t,r) = F(r−t)/r

is purely outgoing and regular in the region and times of interest. A second independent shell F(r+t)/r is incoming until it reaches the origin. Both have positive gradient and kinetic energy on the initial slice. Scale F to prescribe any positive exterior energy, without altering the data observed by the local network. For compact core launches separated by a buffer, total initial energy is additive because the local Hamiltonian density at the initial slice depends only on fields, velocities and gradients at each point. At the end of the observation, the two extensions can have different exterior energy or different incoming versus outgoing conditions. They still agree on S. For a noncompact core the same domain-of-dependence observation applies after a smooth identical cutoff outside K, followed by spatial separation from the additional shell.

This does not construct a failure of the measured R1092 finite R36 criterion. A faraway shell need not change the core's energy in its local aperture during the measured interval. It demonstrates that a successful finite local signal cannot decide a global energy fraction relative to all space or rule out later external disturbances without assumptions about exterior data. Likewise, the observed dispersal of free packets supplies no information about the stability of an isolated nonlinear solution at arbitrarily long times.

There is an additional limitation of an ideal line detector. Without axisymmetry, even arbitrarily dense samples of a free uniform internal field along one axis fail to detect a transverse odd mode. For example, f(t,x,y,z)=∂x g(t,√(x²+y²+z²)) for any smooth finite-energy radial wave g satisfying the free wave equation vanishes on the entire axis x=y=0. Its energy need not vanish in a sphere centered there. This superposition is exact only for the free sector in vacuum. Coupling such a field through a nonlinear core can lift the ambiguity. The example does not justify superposing the odd mode on an interacting R1092 trajectory.

## Exact axisymmetric ambiguity at integer sampling times

Consider the original continuum equation with all internal labels equal. The internal potential and its derivative are identically zero for any shared scalar displacement. Let ρ denote distance from the measurement axis. A real massless solution is

    W(k,t,ρ) = J₀(kρ) cos(kt).

Compare the standing solution S and a packet D,

    S = W(2π) − W(4π)
    D = ∫₀⁴ a(k) [W(k) − 2W(k+2π) + W(k+4π)] dk
    a(k) = k² exp[−(k−1)²/.08].

At ρ=0 and integer t, the sampled phases for the three terms in D coincide, so its value and its first time derivative vanish. The coefficient sums 1−2+1 and k−2(k+2π)+(k+4π) both vanish. The two terms of S likewise agree and have zero velocity. In fact, for either solution all first derivatives vanish there by axial independence and regularity. The raw displacement and velocity data on the sampled line are exactly the same as vacuum at every integer frame. It follows that even the local point energy density at these samples vanishes, while the surrounding energy need not.

Multiply the initial data by a smooth spherical cutoff equal to one through 3000 and zero beyond 4000. This gives finite energy, preserving all observations for |z|≤1500, t≤900 and the entire radius-36 aperture by domain of dependence. At every integer time the standing aperture energy is exactly unchanged. In contrast, the packet field and first derivatives go to zero on compact regions of the uncut solution by oscillatory cancellation. For any chosen finite observation horizon the cutoff can be placed far enough to preserve the packet values to that time. Large exterior support supplies the standing wave and no infinite-lifetime bound object is being posited.

The first displacement-only calculation (`alias.txt`) used two terms, as in its [protocol](alias.md). A stronger follow-up (`aliasboth.txt`) verifies the three-term construction above. For axis-independent fields integrate

    E(R) = 2π ∫₀ᴿ ρ √(R²−ρ²) [(∂t X)²+(∂ρ X)²] dρ.

At 200 the packet's computed E36 divided by its initial E36 is below 10⁻¹⁹ at both quadrature resolutions. This is a numerical illustration, with significant digits at such small output unreliable. The exact cancellations on the sampled axis are analytic. Rescale either field by a constant to give identical initial E36 if desired. This ambiguity requires transverse frequencies outside the coarse numerical grid's band. Both examples are silent to the clock detector and neither is an operational clock. The construction limits what one can infer from temporal undersampling in an unrestricted continuum, without contradicting the observed finite panel.

For an arbitrary finite set of sensor positions and times, there are also finite-energy solutions with exactly zero readings. Use more linearly independent uniform-sector solutions than real linear measurements of field and derivatives, and take a nonzero vector in the nullspace. For an adaptive detector, use the finite requests it would make on vacuum. Induction then ensures the null solution returns those readings along the same request sequence. Distinct positive frequencies k supply independent J₀(kρ) profiles on every open radial interval, as follows from their power series and the Vandermonde matrix on k². Any nontrivial finite combination has positive initial gradient energy on the inner sphere. This nullspace argument demonstrates ambiguity in local energy and does not by itself separate persistence from dispersal at arbitrary sample schedules.

The ambiguity can have a shared **nonzero** time series. Add .01 W(.4) to both fields before the cutoff, then adjust the scale of each invisible part to match E36(0)=4000 by solving the energy quadratic. On the sampled axis both now give displacement .01 cos(.4t) and velocity −.004 sin(.4t). Their energy fractions at t=200 are about 1.000001 and .0000206, respectively. Numerical check (`visible.txt`) at two quadrature densities. This is a scalar oscillation, invisible to the counter-fundamental detector. No nontrivial superposition through an interacting core is assumed.

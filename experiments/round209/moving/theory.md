# Why the velocity of a wave's charge can differ from the velocity of its local clock

Consider an infinite-volume positive-frequency scalar with dispersion Ω(p)=√(m²+c²|p|²). Use its phase convention exp(i p·x−iΩt). Write t from the common focus T=34.35. The R147 stationary radial witness has real coefficient A(q)=f(|q|)/|q| inside its cutoff sphere. Its linear flow is a coherent sum of many velocities. The derivation below fixes a physical observer before interpreting an elapsed age. It does not equate a numerical lattice with a Lorentz-invariant continuum.

## Exact relation at a moving center

For a known boost parameter v, set Γ=(1−v²/c²)^(−1/2). Change variables from rest wave vector q to a laboratory wave vector p by

    p⊥ = q⊥,  p_w = Γ(q_w + v Ω(q)/c²),  Ω(p) = Γ(Ω(q)+v q_w).

The Jacobian of this map is Ω(p)/Ω(q). The coefficient A(q)Ω(q)/Ω(p) then cancels the Jacobian in the Fourier integral. This coefficient is explicitly used for the boosted preparation in this experiment. The scalar solution in the laboratory is exactly the original rest solution evaluated at the transformed space and time. On w=v t the rest coordinate is zero and the rest time is t/Γ. Where the rest phase is invertible and the phase lift is correctly aligned, its clock therefore gives the path age identically. This is a consequence of the assumed mode transformation and the continuum dispersion. It cannot serve as independent evidence for Lorentz symmetry. Finite volume, a finite spatial increment, branch matching, unmodeled components and nonlinear coupling can all break this argument.

At this same position the spatial derivative of the rest scalar vanishes by radial symmetry. In the laboratory

    ∂w U + (v/c²) ∂t U = 0.

The relation holds even when the envelope is rapidly changing. When ∂t U is nonzero the complex ratio gives both a possible center condition Im(conj(∂t U)∂w U)=0 and a velocity v=−c² Re(∂w U/∂t U). It need not be the unique zero. A non-boosted solution may also meet this condition at one instant. [The local test](local/protocol.md) uses a single aperture measurement, fixes a path and tests the later readings without updating the estimated velocity. Its approximation ∂t U≈βP uses β=((1+1/r)/2)² from the limiting canonical normalization.

## Charge current

The integrated signed Klein–Gordon charge is proportional to ∫Ω(p)|B(p)|²dp for laboratory coefficient B. The corresponding integrated axial current is proportional to c²∫p_w |B(p)|²dp. Their ratio V is the integrated charge transport velocity. For densities with a finite absolute first moment it equals the velocity of the charge centroid by continuity. A hard momentum cutoff can give long spatial tails, so the experiment compares V with a circular estimate on a finite torus and avoids assuming a convergent unwrapped first moment.

For the boosted launch, the laboratory measure Ω(p)|B(p)|²dp becomes Ω(q)|A(q)|²dq. Let u=c²q_w/Ω(q). The current divided by charge is therefore

    V = 〈(u+v)/(1+uv/c²)〉,

where the normalized rest weights are Ω(q)|A(q)|². A spherically symmetric rest field pairs opposite u. Averaging each pair gives

    V = v 〈(1−u²/c²)/(1−u²v²/c⁴)〉.

Each nonzero axial rest velocity strictly reduces the magnitude relative to |v| for 0<|v|<c. In particular V/v → 1−〈u²〉/c² as v→0. The quadrature gives .81510379 for this slope. This discrepancy survives in exact continuum theory. It concerns transport of charge on simultaneous laboratory slices. The boost velocity of the rest scalar center and the motion of charge are two different observables.

For a translation of momentum alone, B(p)=A(p−b e_w), b=〈Ω〉₀v/c² with 〈·〉₀ weighted by |A|². Direct integration instead gives

    V = v 〈Ω(q)〉₀ / 〈Ω(q+b e_w)〉₀.

The translated launch has the intended current speed to first order at v=0. It has no exact local phase identity like that of the boosted field.

## Numerical cross-check

[transport.py](transport.py) uses 48- and 96-point quadratures independently on radius and axial cosine. They agree to 10⁻¹¹. A separate sum uses the occupied lattice wave vectors and continuum dispersion. The last two columns give the observed average velocity from the signed-charge circular center in free finite-volume propagation over 29.4 to 39.3. All finite-volume columns use L=120.

| Preparation | v | Integral V | Mode sum | d=2 | d=8 |
|---|---:|---:|---:|---:|---:|
| Boost | .20 | .16382 | .16382 | .15818 | .16500 |
| Boost | .35 | .28966 | .28965 | .27908 | .29158 |
| Translation | .20 | .19723 | .19724 | .18953 | .19721 |
| Translation | .35 | .33569 | .33569 | .32220 | .33549 |

A discrepancy in measured time can reflect the observer, the launch or the propagation. Here the charge observer runs slower than the boosted center even with exact positive dispersion. The local observer seeks a different worldline. Both also require a known rest record, and neither diagnostic establishes a self-contained physical receiver.

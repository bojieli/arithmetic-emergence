# Can a charged field generate the pulse that favored three dimensions?

**A charged disturbance generates a neutral response, but its source persists as the disturbance spreads.** A bounded solution cannot maintain a finite-strength source at a fixed point for a finite time in any of the tested dimensions, even with strong spatial concentration at launch. The three-dimensional result of [R299](../../round299/select/report.md) depends on an externally specified experiment.

## Which premise needed testing?

R299 applied a localized neutral force from time 0 to .8 and then measured displacement during free evolution. In that experiment the low-frequency integral requires D>2 and the high-frequency integral requires D<4. To use the intersection as an explanation of dimension, we would need a reason within the microscopic dynamics for that spatial profile, switching rule and observable.

We started the [same scalar law](../../round297/smooth/smooth.cpp) with no neutral field or momenta. A charged field had the same initial quadratic potential budget E=10⁻⁷ in every main run. We used a single site, a smooth bump of radius .4 and a rapidly alternating bump whose radius shrinks as refinement increases. The last preparation can concentrate bond energy even when its amplitude stays bounded. All three evolved without intervention to time 1.6. The budget specifies the initial state and makes no assumption of exact conservation.

## What controls the neutral response?

Let M be the nonnegative local density of squared bond differences, S a smoothed neutral displacement, h the mesh and tick, n=.2/h and g the known periodic factor. Angle brackets denote a spatial integral. The neutral momentum p obeys the exact identity

    ⟨p′−p⟩ = hg [γ⟨M/(1+S²)^(3/2)⟩ − ⟨S⁵⟩/n²].

At weak launch strength the first contribution is proportional to charged gradient energy. No term switches off when a packet leaves its original position. The charged field would need to have zero gradient everywhere to turn off that leading contribution. The nontrivial phase around a unit square forbids a nonzero field with this property.

For a single-site charged launch of fixed E, the first induced neutral kinetic norm satisfies

    ⟨p₁²⟩/2 ≥ γ² E² h^(2−D)/8.

Even in D=3 the formal point sequence is singular, and the launch amplitude itself eventually exceeds the unit range. An additional bound covers other concentrating profiles. If the physical field remains bounded by one, the time integral of M in a ball of radius ρ about a fixed point tends to zero as the mesh and then ρ tend to zero. Its upper bound scales as ρ^(D−2) for D>2, with logarithmic suppression in D=2. The [proof](methods.md) tests the exact momentum equation against a spatial cutoff and a triangular time weight. It controls possible cancellation by the interaction's divergence term.

## What happened in the simulations?

In all 45 interacting trajectories, the spatially integrated neutral source during the second .8 time units was **95.5% to 102.6%** of its value during the first .8. The three null controls at γ=0 had exactly zero neutral response.

In 3D with side 2 and refinement 16, a single-site launch put 6.93% of the first window's bond source at the origin. The second window had just 0.0112% there and 87.1% beyond radius .4. For the same preparation at the finest tested 2D and 4D grids, respectively 86.0% and 77.5% lay beyond .4 in the second window. A local detector could see a short pulse while the full field still received a sustained drive.

The diagnostic also matters. At time .8 the 3D single-site launch gave mean-subtracted squared displacement integrals of 3.68, 4.20, 4.59 and 4.79 for refinements 2, 4, 8 and 16 after division by (γE)². The corresponding spatial gradient quadratic forms rose from 22.7 to 40.2, 68.7 and 120.7. For the fixed-width smooth launch the last two gradient readings were .264 and .278. These are endpoint measurements in a driven system. They cannot be interpreted as R299's free time average.

## Checks and limits

The largest physical amplitude was .047. Doubling the side at refinement 4 changed the dimensionless integrated drive by less than .0075 in the tested 2D and 3D controls. Lowering E by a factor of 100 in the 3D refinement-4 controls changed the normalized drive, displacement and gradient by less than 10⁻⁸ in relative terms. A direct real five-counter evolution agreed with the reduced calculation within 7.4×10⁻¹¹ in the checked normalized observables. The [protocol](protocol.md), checks (`checks.txt`), [derivation and data key](methods.md) and [replay](replay.sh) are included.

The bound assumes bounded physical amplitudes and finite-strength forcing. In D>2 a second summation by parts extends it to sources following smooth paths of bounded speed and acceleration. It permits sources whose strength goes to zero before measuring a normalized response. The simulation does not settle the long-time behavior of a traveling or spreading source in a growing domain. A useful next test would compute the late-time neutral energy transfer from freely propagating finite-width charged packets, retaining their full time dependence and separating the spatial mean. That would test a quantity the microscopic coupling actually generates.

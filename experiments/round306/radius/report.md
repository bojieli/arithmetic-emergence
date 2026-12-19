# A test that tolerates unknown pulse width

The R304 detector failed even on the target rule when we changed the preparation radius. The uncertainty can be included directly in the test. For the specified shape, eight observations distinguish a constant nonzero commutator from the alternatives even when both radius and gain are hidden.

## Question and decision

Each of 3,125 functions f assigns a change of the internal label mod 5 to a positive y step according to x mod 5. For the 20 target functions, f(x+1)−f(x) is a nonzero constant. They all have the same return after relabeling. The remaining 3,105 lists reduce to 84 other representatives under the same symmetries. We launch a spatial grating on x and y multiples of five, localized on label zero, with identical initial slices. A product of cos¹² envelopes goes continuously to zero at distance R along each coordinate. The unknown radius lies between 36 and 80. The side is twice the radius. A receiver at label zero at the origin observes the free response at times 4,8,…,32.

Normalize the eight readings to unit length. The distance D is the smaller Euclidean distance to either sign of a normalized template, removing an unknown fixed signed gain. Use 1,025 target templates spaced uniformly in u=1/R². The acceptance radius .02818990 is half the minimum distance from a negative grid vector to any target grid vector. The closest pair has negative rule 01034 at R=36 and positive R≈36.0703. Negative and positive radii need not agree.

## Interpolation between tested radii

The smooth-limit spectrum from R304 gives each time coordinate as a weighted mean of

    cos(t √(A+uM)),    A=αK₀λ,    M=α(1+K₀)π² |k|².

The weights are nonnegative with sum one. Each k component is distributed as a centered binomial with 12 trials of probability 1/2. It follows that E|k|⁴=130.5. The second derivative with respect to u is bounded by t⁴M²/12. Indeed the remaining factor after differentiation is (sin z−z cos z)/(4z³), with z=t√(A+uM). Integrating s sin s from 0 to z bounds its absolute value by 1/12, including the limiting case z=0.

Thus the vector lies within E=8.889×10⁻⁵ of the straight chord between consecutive unnormalized grid vectors, by the interpolation remainder Δu²/8 times the vector bound. For neighboring vectors of lengths a,b and ordinary angle θ, the chord has length from the origin at least m=min(a,b)cos(θ/2). Its normalized direction lies within 2sin(θ/4) of at least one normalized endpoint. The total deviation bound is

    2 sin(θ/4)+2(E+10⁻⁸)/m.

The extra allowance covers the estimated effect of merging eigenvalues rounded to 11 decimal places. The derivative in A has magnitude at most t²/2. Arithmetic uses floating point and the eigensolver is not interval-certified.

The target deviation is at most .000627. Over negatives the smallest grid gap minus the corresponding deviation is .055809. Subtracting the target deviation gives a lower separation estimate .05518 between the continuous families. The classifier uses the finite grid itself. Its minimum smooth margin after interpolation is .02756. This bound is for the specified smooth equation with numerical inputs. The finite-step runs below are separate.

## Tests at finite resolution

After freezing the above detector, we evaluated every representative at R=37,43,53,67,79. Exact timing gives zero errors at d=4,16,64. At d=1 every target is rejected. At d=2 only R=37 passes on the target. No negative list is accepted at exact timing.

To test independent ±2 tick errors we enclose all possible observations in a box. At first we bounded its Euclidean radius e about the exactly timed reading y. For e below ||y||, the angular change is at most arcsin(e/||y||), hence the change in D is at most twice the sine of half that angle. At d=64 this suffices even with extra per-coordinate errors below .00324 times the launch amplitude. At d=16 this certifies all negatives but leaves the positive class unresolved.

We then tightened only the d=16 positive bound. For the target template v closest to the exactly timed value, the acceptance cone

    v·q ≥ (1−radius²/2) ||q||

is convex because v is unit length. All 256 vertices of each timing box, enlarged by ±.00025 per coordinate in normalized launch units, lie within this same cone with positive dot product. The largest vertex distance is .02755. The negative bound permits at least .000526 per coordinate. Thus at d=16 and 64 all tested radii pass with timing error and .00025 additive tolerance. The tighter vertex check was motivated by the initial inconclusive bound. The additive tolerance scales with the unknown gain at the detector. We leave the other inconclusive timing bounds unresolved.

No claim follows for arbitrary envelopes, independently varying box length, or nonlinear strength. The assumed grating already supplies the relevant periodicity, and the observable recognizes a class of arithmetic relations on residues.

Run sh replay.sh to reproduce the decisions and vertex checks. Run FULL=1 sh replay.sh with NumPy to repeat the spectral calculation, comparing with archived values up to numerical tolerance.

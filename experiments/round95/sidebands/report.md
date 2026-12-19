# A strong carrier can amplify transverse errors selectively

**A small transverse modulation grew by a factor of about 31 at one carrier amplitude and stayed near its launch amplitude at another.** This occurred for spatially extended plane waves. The same behavior cannot be assumed inside a moving localized packet.

## Test of the microscopic dynamics

[Round 91](../../round91/strong/report.md) estimated the frequency shift of unforced upper-band plane waves at q=2π/40 as a function of intensity I=α². Its variation at high amplitude raises a further question. How strongly does the field react when the launch amplitude varies across a transverse direction?

Take the exact nonlinear wave in the periodic 400-value representation, indexed by x modulo five, d=w+8z modulo 40 and checker parity. Perturb both its initial slices by their derivative with respect to amplitude, multiplying by exp(i·0.2ky). Here k is transverse wave number in model units. The microscopic force is differentiated on the actual time-dependent field. Links moving j steps along y gain the factor exp(i·0.2kj). This closes a complex tangent system on the same 400 states for each k.

At each observation the detector removes the common amplitude among the five counter copies and sums the remaining squared magnitudes. The square root divided by its launch value is the reported gain. The [protocol](protocol.md) tests 11 amplitudes and six wave numbers. A growing finite-time tangent response does not prove asymptotic exponential instability. In particular, a uniform change in initial amplitude can change frequency and cause an accumulating phase difference.

## Approximate prediction

Under a scalar envelope equation with nonlinear frequency shift f(I), a small modulation about a uniform state obeys

    i b′ = Ωb + I f′(I)(b + conjugate(b)),    Ω=Dk²/2.

D is the transverse curvature of the carrier band. For a real amplitude increment b(0)=1 the real part oscillates with squared frequency Ω[Ω+2If′(I)]. A negative squared frequency gives hyperbolic growth. At zero wave number there can be phase shear even without that mechanism. We compare f′=g from the weak cubic theory against centered secants of the measured strong-plane shifts.

At α=1 and 10, cubic predictions of the gain at tick 2048 differed from the microscopic values by at most 0.179% relative. Across the 30 cases at α≥50 the median absolute log-gain discrepancy fell from 1.842 under the cubic theory to 0.509 under measured secants. The latter still corresponds to a typical multiplicative discrepancy near 1.66. Agreement of the original waves' frequencies does not suffice to predict their stability.

## Controls and exceptions

At amplitude 80 the k=0.15 perturbation grew by a factor 5.24 by tick 2048 and 31.5 by tick 4096. The uniform k=0 control grew by 4.46 by the latter time. At amplitude 100 the k=0.15 gain at tick 4096 was 0.984, but the uniform perturbation grew by 10.66 and the k=0.05 perturbation by 5.06. The suppression at one wave number does not establish general stability. The k=0 tangent at amplitudes 10 and 60 agreed with centered differences of independent nonlinear trajectories to within 1.2 × 10⁻⁷ relative at tick 2048.

An [additional nonlinear test](finite.md) used an explicit 210-site transverse ring and a real sinusoidal amplitude modulation at k=2π/42. The full field has 84,000 values. The detector directly measures the first transverse Fourier component of the counter contrast after 2048 and 4096 ticks. At modulation amplitudes 0.0001 and 0.001 all eight measurements agreed with the corresponding tangent predictions within 0.123%. At 0.001 the measured gains at tick 4096 were 31.389 and 0.988 for carrier amplitudes 80 and 100 respectively. At a much larger initial modulation of 1 they were 26.41 and 0.986. The stronger modulation reduces agreement with the tangent approximation in the amplifying case.

The tests give a specific perturbation for which the exact nonlinear rule and its tangent agree. A finite localized packet has an intensity gradient and a finite transit time, and cannot be modeled as this extended carrier without further evidence.

## Replay

Run sh replay.sh using Python 3 and a C++17 compiler. The script regenerates the tangent calculations, finite-amplitude controls and independent transverse-ring tests. The weak coefficient and measured plane shifts are supplied separately. All gains use the same unperturbed launch in each tangent case. Bytewise reproducibility can depend on compiler rounding.

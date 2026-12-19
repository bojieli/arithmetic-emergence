# Where does a single-band approximation have protection?

For the seven-node Hamiltonian of [R365](../../round365/cone/report.md) the lowest charged rest modes cannot split resonantly into two positive-frequency modes. Two waves from the same lowest band near rest also cannot merge resonantly within explicit momentum balls. At finite momentum the latter statement fails. A microscopic nonlinear simulation reproduces the predicted conversion. This [test](protocol.md) addresses a necessary assumption of the [weak-binding calculation](../../round366/binding/report.md).

## A global lower bound on the charged spectrum

The counter character r labels dependence exp(2πirz/5). Translation of all counter labels commutes with the equations, so quadratic products add characters modulo five. In a reduced X,Y momentum cell the five-by-five rest stiffness is

    Hᵣ = [diag(4−2cos(2πrx/5)) − X − X†]/8,

where X cyclically shifts the five x residues. The W momentum is zero at rest. For each spatial direction define

    D(p)=Σ wⱼ exp[i(1−5j)p],    T=2−2cos(5p),    G=(T+T²/12)/25.

Here wⱼ interpolates at 1/5 from integer nodes −3 through 3. With R the internal unitary, the axis contribution at p is G I + (2I−DR−conj(D)R†)/8. Its difference from zero momentum lies between G−|D−1|/4 and G+|D−1|/4 in quadratic form.

For |p|≤π/5, [bound.py](bound.py) proves |D−1|≤4G. Put x=cos p. The polynomial [16G²−|D−1|²]/(1−x)² has positive rational Bernstein coefficients over [809/1000,1], containing the required interval. Also G≤p² by arcsin y≥y+y³/6 with y=sin(5|p|/2). Thus the shift in every ordered squared frequency is between zero and 2|k|² for a reduced momentum vector k. Folding X changes the basis and folding Y permutes residues for nonzero character. W is unrestricted for the lower bound since its entire symbol is nonnegative. The neutral outputs considered below are at small total momentum with all X aliases retained.

The lowest charged frequencies are 0.359436 for r=±1 and 0.415627 for r=±2. Splitting into two charged waves costs at least twice the smaller gap. Splitting into a neutral wave and a charged wave of the original character costs more than the incident rest frequency whenever the neutral frequency is positive. The zero-frequency mean remains available, including the slowly varying field central to R366.

## Two into one

If each incident wave has |k|≤κ and the same rest gap m, their summed frequency squared lies in [4m²,4m²+8κ²]. Every outgoing band with rest gap f lies in [f²,f²+8κ²] at the sum momentum. Disjoint intervals exclude a resonance. The wave centers are in the original near-zero cell with no additional Y or W carrier. For a real standing wave allow either sign of the incident counter character.

| Incident magnitudes of character | Output character up to conjugacy | Certified κ in radians per site |
|---|---|---|
| 1 | 0 | .089 |
| 1 | 2 | .069 |
| 2 | 0 | .172 |
| 2 | 1 | .052 |

[exact.py](exact.py) brackets each of the five charged eigenvalues using determinant signs in the rational field extended by √5. The intervals are disjoint. Neutral rest eigenvalues are zero and (5±√5)/16. These are sufficient radii, not sharp cutoffs. The smaller radii printed by bound.py use a separate Lipschitz estimate.

## Finite-momentum exception and direct test

The axial search in axis.py uses two identical incident waves moving along W. For character one it found a nonzero overlap with the top band of character two near k=0.39987446. We tested this on a periodic W length of 110 at index 7 and neighboring controls 6 and 8. The finite-size mode is nearly resonant. We used d=2,h=1/2, X period five, five labels and exactly Y-independent data. The equations preserve this subspace. The full field on it evolves without filtering, external driving or imposed time dependence. These periodic traveling waves differ from a localized resting object.

For t=tanh q, c=exp(t+t²/2) and P=cp, the equations are q′=cP, P′=−c∂V/∂q for the exact potential energy V. The solver uses fourth-order Runge–Kutta. Initialize q and P with positive Fourier coefficients εu and −iωεu plus conjugates for the incoming unit eigenvector u. Let b denote the output eigenvector and Ω its frequency. For the two W gradient rows g(k) in axis.py, the predicted forcing divided by ε² is F exp(−2iωt) with

    F = (b·u²)[−3ω²−g(k)·g(k)−2conj(g(2k))·g(k)].

The dot here is bilinear. The kinetic term gives −3ω². The two other terms are the variations of the local gradient energy. In the output mode the change in exp(iΩt)(q′−iΩq) divided by ε² is F times the integral of exp[i(Ω−2ω)t]. We removed the quadratic initial velocity contribution from q′=cP. The initial displacement has no output component.

At ε=.0001, time 160 and step .05, the normalized magnitude was .300113 against .300132 predicted. Complex relative error was .001485, versus .001570 at step .1. Doubling ε at step .1 raised the error to .006008. Neighboring modes gave .039619 and .027310 against .039621 and .027324 at the smaller amplitude and step .1. The small relative error concerns the isolated conversion signal. There is no demonstrated macroscopic depletion.

## Limits

The exclusion addresses exact quadratic resonances under specified spectral restrictions. A localized packet has tails, the neutral difference-frequency response remains, and higher-order or many-wave channels can transfer action. The calculation does not prove persistence for a binding time, formation from disorder or universal action conservation. Next measure the actual spectral weight of a prepared bound profile outside these radii and compare against the evolution time before outgoing waves return.

Run bash remote.sh to replay on cloudml. The numerical axial root scan is a witness search. Only the lower bounds and near-rest exclusions use exact certificates.

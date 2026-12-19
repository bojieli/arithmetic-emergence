# A topological obstruction that survives errors

A continuously wound phase need not be a reusable operand. There is a quantitative way to say this without assuming uniformly spaced phases, a constant rotation rate, or any particular Hamiltonian.

Let $\theta\mapsto\rho_\theta$ be a continuous qubit family on the circle. Suppose the projection of its Bloch vector onto the equatorial plane never vanishes, has radius at least v and winds a nonzero number of times. One deterministic channel must approximate $\rho_{\theta+\phi}$ from independent $\rho_\theta,\rho_\phi$ for every pair. Let $\varepsilon$ denote its worst trace-distance error. Then for $\varepsilon<0.08$,
$$
v\le 8\varepsilon+h,\qquad h=(1-\sqrt{1-8\varepsilon})/2 .
$$
In particular **every pure equatorial winding**, however uneven, requires error at least 0.08. This is a lower bound, with no claim of sharpness. For the uniform standard phase the sharp value is $1/4$ from the two-input fidelity bound and its equatorial attaining channel.

**Proof by refinement.** Restrict the very same channel and state family to each prime-order grid with prime $q\ge5$. The robust Fourier theorem forces the large-mode subgroup to have size one, since otherwise the required dimension exceeds two. In the n-input smoothing proof use $n=3$ and subtract the constant term $r_0^2=1$ from $\sum r_k^2\le d$. This gives a pointwise distance at most $4\varepsilon+h/2$ to the grid mean. Any two states on the grid are therefore within $8\varepsilon+h$ of one another. Arbitrarily fine prime grids and continuity extend that diameter bound to the whole family. A nonzero winding visits opposite directions, since omitting any direction allows a continuous single-valued angle and hence winding zero. These projections are at least $2v$ apart in Bloch coordinates, implying trace distance at least v. This proves the claim.

More generally every continuous finite-dimensional **exact** circle adder has a constant state family. Take primes larger than the support dimension and use exact closure on each grid. Every grid collapses to its zero label. By continuity so does the circle. The same reasoning applies coordinatewise on a torus. A torus of input labels, a winding of observed states and a reusable family of winding-changing gates are three different physical specifications.

**What this says about the proposed light model.** A field could carry a winding observable, and its time evolution could realize a known transformation. Establishing intrinsic arithmetic would still require specifying independent preparations, a physical interaction that composes them, a way to supply a fresh output, and observations that distinguish rival mechanisms. The quantum-channel assumptions here describe one possible interface. They do not follow from the [electromagnetic geometry preprint](https://zenodo.org/records/24616012). None of these calculations derives spacetime from light or establishes a connection to absolute shtukas.

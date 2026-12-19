# Exact product thresholds by outward-rounded certificates

Use $r$ copies per input of $|\psi_a\rangle=(|0\rangle+e^{2\pi i a/q}|1\rangle)/\sqrt2$ and require one exact $|\psi_{ab}\rangle$ by a deterministic channel for every input pair. The pure-state Gram criterion in the addition chapter applies. See [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227). Choose the real-overlap gauge $e^{-\pi i a/q}|\psi_a\rangle$ for each integer lift. For the target choose lift ab separately at each input pair. A different lift changes only a vector sign.

For odd q no output overlap vanishes. The only candidate environment Gram matrix is the real symmetric matrix

$$
W_{(a,b),(c,d)}=\frac{\cos^r(\pi(a-c)/q)\cos^r(\pi(b-d)/q)}{\cos(\pi(ab-cd)/q)} .
$$

Its diagonal is one. It supplies the required dilation exactly when positive semidefinite. Extra input copies may always be discarded, so testing two consecutive values bracketing a switch proves minimality.

|Odd q|Least r per side|First negative pivot at r−1 (1-based)|Negative pivot upper bound|Minimum pivot lower bound at r|
|---:|---:|---:|---:|---:|
|3|3|6|−0.715|0.787|
|5|11|20|−1.865|0.659|
|7|25|39|−0.175|0.588|
|9|45|59|−0.784|0.459|
|11|72|83|−0.818|0.393|

**Certificate method.** Run python3 certify.py in this directory. Entries are integer intervals in units of $2^{-192}$. The script encloses π using $16\arctan(1/5)-4\arctan(1/239)$ with alternating sums of lengths 68 and 69. This identity follows by tangent addition and checking the quadrant. Reduce cosine arguments by symmetry to $[0,\pi/2)$. Evaluate the Taylor series using rational arithmetic at both endpoints, bounding its tail between the partial sums through powers 72 and 74. Monotonicity on the enclosing interval and outward rounding give certified cosine bounds.

For each lexicographically ordered pair index k, require a strictly positive lower bound on the leading pivot before taking the Schur complement. For i,j after k the update is $A_{ij}\leftarrow A_{ij}-(A_{ki}/A_{kk})A_{kj}$, rounding both operations outwards. A strictly negative upper pivot bound following positive pivots certifies indefiniteness by congruence. All positive lower bounds certify positive definiteness. Each pivot interval is archived in certify.json. The program refuses to decide an interval containing zero. No such case occurs here. The integer thresholds above are verified by these sign checks, independently of a floating-point eigensolver.

**Parity.** For even $q\ge4$, $(0,q/2)$ and $(1,q/2)$ have nonorthogonal inputs for every finite r but orthogonal targets, excluding exact conversion. At q=2 one copy per side suffices by measuring in the X basis.

**Reusability.** For odd $q\ge3$, returning r copies at the same redundancy is impossible. The restriction b=1 forces all environment vectors on that row to coincide because the input and output vector overlaps there agree and are nonzero. Compare that row against (1,0). Its target is zero, so the ratio $\cos^r(\pi(a-1)/q)\cos^r(\pi/q)/\cos^r(\pi a/q)$ must be independent of a. At a=0 and 1 it is respectively $\cos^{2r}(\pi/q)$ and 1, impossible. Thus exact single-output transformation and preservation of the original input redundancy are distinct tasks.

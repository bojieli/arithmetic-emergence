# When can a physical phase serve as a counter?

**Result.** A successor can visit infinitely many different quantum states in two dimensions. A decoder given a single final qubit can still identify at most two equiprobable labels' worth of success. The operational distinction is between injectivity and distinguishability. This section treats the successor as a specified unitary. Its implementation and its clock are outside the experiment.

## One-shot and repeated-preparation bounds

Choose a label uniformly from M candidates, prepare a state $ρ_j$ and discard its history. Allow any measurement, including collective processing and randomized decisions. Absorb all decision rules into positive operators $E_j$ summing to identity on the accessible support. If the support has dimension d, then

$$
P_{\mathrm{success}}=M^{-1}\sum_j \operatorname{tr}(E_j ρ_j)
\le M^{-1}\sum_j\operatorname{tr}(E_j)=d/M.
$$

The inequality follows from $0\le ρ_j\le I$. Cap every bound at 1. For an additional common replacement channel $ρ_j\mapsto ηρ_j+(1-η)τ$ the optimum is exactly $ηP_{\mathrm{opt}}+(1-η)/M$ because the second term is independent of the decoder. For r identical pure-state preparations use the symmetric subspace of dimension $\binom{d+r-1}{r}$. The latter count follows by counting occupations of d basis states summing to r. Repetition needs independent access to the same preparation. It cannot be replaced by rereading a single unknown qubit.

For the pump's one-particle ring with L cells and two orbitals, $d\le 2L$. A sharp shift restricted to orbital A has $d\le L$. Counts separated by L then give identical states up to global phase. With four complete periods as the prior, the success probability is at most 1/4 even with arbitrarily many copies. This stronger bound follows by grouping identical labels into equivalence classes. It applies irrespective of a randomized decoder. An external trajectory, side channel, multiple particles or extra reference system carrying label information changes the bound's assumptions.

## An exactly solvable phase experiment

Start from $(|0\rangle+|1\rangle)/\sqrt2$. One successor multiplies the second amplitude by $e^{2πi/M}$. After j applications the relative phase is $φ_j=2πj/M$. The following calculations use a stable known phase reference. With no such reference, independent uniform phase randomization erases the label.

For r copies, group basis strings by Hamming weight modulo M. Write $p_s=2^{-r}\sum_{k\equiv s\pmod M}\binom{r}{k}$. In a normalized bucket basis the amplitudes are $\sqrt{p_s}e^{isφ_j}$. The optimal joint success probability is

$$
P_{\mathrm{joint}}=\frac{1}{M}\left(\sum_{s=0}^{M-1}\sqrt{p_s}\right)^2.
$$

**Proof.** The triangle inequality bounds the norm of $\sqrt{E_j}|ψ_j\rangle^{\otimes r}$ by $\sum_s\sqrt{p_s}\sqrt{(E_j)_{ss}}$. On summing the squared bound over j, each cross coefficient $\sum_j\sqrt{(E_j)_{ss}(E_j)_{tt}}$ is at most 1 by Cauchy–Schwarz and completeness. Equality is attained by the Fourier measurement with vector components $e^{isφ_j}/\sqrt{M}$ on occupied buckets. Their outer products sum to identity there by Fourier orthogonality. See [Eldar and Forney on geometrically uniform ensembles](https://arxiv.org/abs/quant-ph/0005132).

**Local decoder.** Measure half the copies along X and half along Y, allocating an unmatched copy to X. For label j the plus probabilities are $(1+η\cos φ_j)/2$ and $(1+η\sin φ_j)/2$, assuming independent depolarization to the maximally mixed state and linear visibility η. Given two observed plus counts, choose the highest product-binomial likelihood. decoder.py sums the maximum likelihood of every count pair divided by M. This is deterministic enumeration with floating-point arithmetic, so no sampling confidence intervals are involved.

|Copies for 16 labels|Ideal optimal joint|Local X/Y|Local X/Y, η=0.8|Local X/Y, four periods, η=1|
|---:|---:|---:|---:|---:|
|1|12.50%|12.50%|11.25%|3.13%|
|16|61.42%|51.94%|37.57%|12.98%|
|64|95.54%|87.22%|67.64%|21.81%|
|256|99.998%|99.85%|94.96%|24.96%|

The final column uses 64 labels with period 16. The program checks the joint formula against explicitly computed Fourier probabilities, tests zero contrast, and checks the alias ceiling. It enumerates 36 combinations of alphabet size and copy budget. A high ensemble success rate does not grant single-shot access to the same number of bits.

## A counter without exact repetition

Change the turn per successor to $α=\sqrt2-1$. All integer labels give distinct physical rays. Compare just labels 0 and q with equal prior. Their squared overlap is $c=\cos^2(π qα)$. The difference of their r-copy density matrices has two nonzero eigenvalues $\pm\sqrt{1-c^r}$. Projection onto its positive eigenspace maximizes the binary advantage, giving $P=(1+\sqrt{1-c^r})/2$, the [Helstrom decision rule](https://arxiv.org/abs/0810.1970). A success threshold of 95% requires $c^r\le 0.19$.

|q|Nearest full turns p|Ideal one-copy success|Minimum copies for 95% binary success|
|---:|---:|---:|---:|
|2|1|75.66%|6|
|12|5|54.62%|194|
|70|29|50.79%|6,597|
|169|70|50.33%|38,447|

These are deliberately difficult pairs. For the Pell sequence $(p,q)\mapsto(q,p+2q)$ beginning at (1,2), $|(p+q)^2-2q^2|=1$. Thus $|qα-p|=1/(q(\sqrt2+1)+p)$ and $-\log c\sim π^2/(8q^2)$. The required copies grow as $8\log(1/0.19)q^2/π^2$. This is a necessary resource cost for uniform worst-case 95% performance on an alphabet containing those two labels, even when the decoder is told the pair. No claim of identical scaling for arbitrary optimized encodings is implied.

## Laboratory discrimination protocol

For M=16 and r=64 randomly choose a hidden j, prepare 64 independent equatorial qubits with that phase, and supply the decoder only the two outcome counts. Equalize waiting time and independent preparation noise across labels. Record a fresh visibility calibration before revealing j. Run a second arm with j uniform on 0 through 63 and identical phase grouping. Use independent labels and preparation blocks across trials. Predeclare trial count, treatment of losses, tie breaking and significance level before acquisition. As a negative control, independently scramble phase on each preparation. For 1,000 independent blocks per arm, compare observed correct-block counts to the one-sided binomial upper tail under ceiling 1/4 in the four-period arm and 1/16 in the scrambled 16-label arm, using 0.025 per test for family-wise 0.05. Significant excess would indicate accessible label information outside the assumed endpoint model or invalid independence. A deficit versus the local likelihood prediction could indicate drift, visibility error or added decoherence. No laboratory measurements have been made.

Run `python3 decoder.py` in this directory to regenerate decoder.json using Python 3.10+ with no dependencies. The experiment addresses information capacity; it cannot establish that nature chooses a particular arithmetic encoding.

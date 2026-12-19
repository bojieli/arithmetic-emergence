# Multiplication on a uniform ring with a reusable result

**A static, spatially homogeneous nearest-neighbor Hamiltonian can carry out two multiplications with a fixed number of unit steps.** The construction needs local conditional logic, unary input copies, a stored instruction sequence and a prepared wave packet. The ring alone does not generate multiplication.

## Audit of the earlier register

We independently transcribed the earlier four blocks. With scratch registers initially zero, the first block advances $x$ to $a$. The next adds $x$ to the output $b$ times. The reverse blocks restore $x,y$ while adding zero to the output. Repeating with the first result and $c$ gives $abc$ modulo $p$. All 2,400 triples across moduli 2, 3, 5, 8 and 12 passed. The earlier clock already uses a fixed number of links. Its number of active additions depends on the inputs, and its perfect endpoint transfer requires position-dependent hopping strengths.

There is a precise limit on further simplification. Suppose changing $a$ by one acts on the launch state by a shift that commutes with the Hamiltonian and leaves the output measurement unchanged. The measurement distribution then cannot depend on $a$, at any time. Taking $b=c=1$ contradicts correctness. Even allowing a fixed output displacement per input shift fails because the required displacement depends on the other inputs. This excludes independent translation symmetry of the operand registers. It does not exclude spatial translation symmetry of the underlying Hamiltonian.

## A fixed local rule

A mobile carrier has two counters $w,z$ modulo $2p$ and a flag $f$. It begins in $(0,0,1)$. Residues are stored doubled so that two consecutive signed steps can realize either a net advance of two or zero. Read an even counter by halving it. The same encoding works for even and odd moduli.

Each bond stores a read-only instruction, two bits and a forward or inverse marker. No cell contains a precomputed product. Every forward move applies one local permutation, every backward move applies its inverse. There are no input-dependent paths or skipped counter operations. The directions of counter steps depend on the data. If one counts positive and negative signs separately, their frequencies necessarily encode information.

1. **Write the product.** For each of the $p^2$ pairs $0\le i,j<p$, load two separate unary bits $[i<a]$ and $[j<b]$. Advance $w$ by $+1$ when both are set, and by $-1$ otherwise. Follow with an unconditional $+1$ step. Exactly $2p^2$ signed unit steps produce $w=2ab\bmod 2p$.
2. **Read the product inside the next operation.** For each $0\le j<p$, scan $i=0,\ldots,2p-1$. Toggle $f$ if $w=0$. Advance $z$ by $+1$ if $i$ is even, $j<c$ and $f=1$, and by $-1$ otherwise. Decrement $w$ by one. Toggle $f$ again at the block end. Parity, the end marker and the unary bit for $c$ come from the tape.

Write $r=ab\bmod p$. Each scan visits zero exactly once at $i=2r$. Thus $f$ is open precisely for the first $2r$ positions. The scan restores $w,f$. Over all scans there are $rc$ positive steps and $2p^2-rc$ negative ones, giving $z=2rc\bmod 2p$. The final carrier contains both products. Reversibility holds for every possible carrier state. Invert the end toggle, undo the decrement, reverse the signed step and undo the zero toggle. We checked every local state and instruction for the five smaller moduli.

If the second stage ignores the flag and always treats it as open, $z$ vanishes modulo $2p$. Only 836 of 1,728 triples pass at $p=12$, exactly the zero products. This control keeps the same step counts, the same tape and the same first result.

## Uniform Hamiltonian and the cost of transport

In the one-carrier sector, write $P_s$ for the local permutation associated with cell symbol $s$. The Hamiltonian sums the same term on every ring bond $t$,
$$
\sum_s |s\rangle\langle s|_t\otimes |t+1\rangle\langle t|\otimes P_s
+\text{Hermitian conjugate}.
$$
Equivalently a carrier hops into an empty neighbor and changes its internal state in that hop. The tape is stationary. Homogeneity applies to the full rule. Fixing the tape selects a spatially patterned sector. Nearest-neighbor locality applies along the ring and the counters change by at most one step. The carrier's internal dimension $8p^2$ grows with the modulus. The conditional permutation including the zero test is an assumed local interaction.

The forward sequence has $D=4p^2$ bonds. Insert $L$ idle bonds before and after it, then append the reversed sequence of inverse moves including idle bonds. The net permutation around the ring is identity. Relabeling the carrier by the inverse cumulative permutation at each position reduces the Hamiltonian exactly to uniform ring hopping. On every site from $L+D$ through $N-L-D$ inclusive the carrier holds the answer, independent of which way the amplitude traveled.

Use $\sigma=D^{1/3}$, choose $N$ as the smallest power of two at least $2(D+2\lceil6\sigma\rceil)$ and set $L=(N/2-D)/2$. Start a normalized wave packet proportional to
$$
e^{-j^2/(4\sigma^2)}(-i)^j,\qquad |j|\le\lceil6\sigma\rceil .
$$
The dispersion $2\cos k$ has velocity 2 and vanishing quadratic curvature at $k=-\pi/2$. At time $N/4$ the packet reaches the opposite side. We evaluate every Fourier component with its exact phase and count the probability in the answer interval. No intermediate measurement or switching is used.

At $p=12$ the ring has 2,048 bonds, the read time is 512 and the probability outside the answer interval is $3.41\times10^{-10}$. A point launch placed only 0.429 of its probability in that interval. A packet with the same envelope and flat phase placed less than $3\times10^{-10}$ inside. Across eight tested moduli from 2 through 96, the worst leakage using the directed packet was $8.84\times10^{-6}$ or less. For $p=2$ and all operands one, a direct expansion of the coupled Hamiltonian in position and carrier coordinates agreed with the Fourier prediction to $1.96\times10^{-14}$ in state norm. Larger tests use the exact change of basis. These probabilities are finite numerical results, with no claim of perfect transfer or a uniform asymptotic error bound.

## What the symmetry costs

Length, preparation of repeated unary data and read time scale as $p^2$. At fixed tape the one-carrier space has $8p^2N$ basis states. For $p=12$ this is 2,359,296 states. Treating the tape itself as a variable register adds many sectors, so this count cannot be compared directly to a network that stores every input in its configuration space. A coherent input would need reversible preparation of those copies. The second stage reuses the intermediate product internally. This experiment does not test indefinitely many stages, erase the input tape or stabilize the answer forever. Running into the inverse segment eventually undoes the calculation.

Reproduce with `python3 run.py` using the Python standard library.

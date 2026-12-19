# Can a stored product control a second multiplication?

A time-independent wave network can do it with a supplied input-sensitive routing rule. The physical resources include a separate progress coordinate and a large configuration space. This construction tests sufficiency. It does not derive multiplication from central shifts alone.

## Fixed wiring

Choose modulus p. A site carries seven coordinates $(a,b,c,x,y,w,z)$ modulo p and an additional position t from zero to $D=8(p-1)$. The inputs are a,b,c. Initialize x,y,w,z and t to zero. Between consecutive positions put a reversible permutation $U_t$. For each block, repeat the same operation with threshold k running from zero to p−2 and do nothing when the threshold fails.

1. Move x forward by one if k is less than a.
2. Move y forward by one and add x to w if k is less than b.
3. Reverse the first block.
4. Reverse the second block with the current value of x.

At the midpoint x and y are zero and w equals ab modulo p. Repeat the four blocks with a replaced by w, b by c, and w as destination replaced by z. Each comparison reads a register left unchanged by the corresponding operation. Thus each link really is a permutation. All p³ triples pass through one fixed graph per p, with no intermediate measurement. A ring shift alone cannot make these comparisons. The conventional order of residues 0 through p−1 and the ability to use a register as a control are additional structure.

## Wave dynamics

Let $H=\sum_t J_t(|t+1\rangle\langle t|\otimes U_t+\text{adjoint})$ with $J_t=\sqrt{(t+1)(D-t)}/D$. Use $i\dot ψ=Hψ$. Relabeling the state at each position by undoing all earlier permutations turns the evolution into disjoint weighted paths. The path Hamiltonian is the restriction of the sum of D independent bit flips divided by D to states symmetric under interchange of bits. The normalized equal superposition of strings of weight t has the displayed hopping coefficients by counting adjacent strings. Each bit flips with amplitude $-i\sin(τ/D)$ at evolution time τ. The final probability is therefore $\sin^{2D}(τ/D)$. At $τ=πD/2$ all amplitude reaches the correct endpoint. An identity shift makes H nonnegative with no change to probabilities.

## Checks and costs

At p of three the code constructs the permutation and its inverse for every link and every register state. It evolves a coherent superposition of all 27 triples via a truncated exponential with 24 subdivisions. The error in the final state norm difference is below $10^{-10}$. For p of 3, 5, 8 and 12 we enumerate all operands and evolve the common reduced path by Runge–Kutta. At p of 12 all 1,728 triples pass. Disabling the read of w leaves z at zero and still passes 836 cases, because their products vanish. Replacing adjacency by the weighted graph Laplacian up to sign changes endpoint probability to 0.00266 at the same time. With independent Gaussian relative edge errors of 5 percent the mean over 20 paths is 0.796. Reading 5 percent late gives 0.581.

The full network has $(D+1)p^7$ sites. Larger tests exploit the exact path decomposition. The implementation trades space and specially chosen couplings for the absence of a timed controller. The product travels as a register coordinate. No ordinary integer labels emerge without an encoding.

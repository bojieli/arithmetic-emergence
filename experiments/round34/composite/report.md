# What dimension does the neutral bound pair explore?

For both mobile choices of constituent hopping, each of 70 tested bound branches has three positive inverse masses at rest. Its low-energy state count near zero center momentum therefore has the exponent of a three-dimensional massive particle. Strong binding reduces the directional discrepancy and also suppresses motion and label readout. With one constituent exactly immobile, the same rest energies occur in a completely flat band. A rest spectrum alone cannot establish even one direction of transport.

## Full three-dimensional relative problem

Take the first-order Hamiltonian of round33/pair at period 12. A constituent has hopping $1+\epsilon$ and the other $1-\epsilon$, with opposite cell phases $B=2\pi r/12$ and −B. They attract by U at zero relative displacement. For center momentum K, integer relative vector d and unit directions $e_j$ along X,Y,W, set
$$
q=(K_x-Bd_y,K_y+Bd_x,K_w),\qquad
t_j=2\cos(q_j/2)+2i\epsilon\sin(q_j/2).
$$
The bound level E is obtained from
$$
(H_Kg)(d)=-U\delta_{d0}g(0)
-\sum_j[t_j(d)g(d+e_j)+\overline{t_j(d)}g(d-e_j)] .
$$
Because $|t_j|\le2$, the hopping norm is at most 12. The contact trial state lies below −12 for U greater than 12 and a rank-one attraction permits only one such level. The separated band is analytic near K = 0. The calculation keeps all three relative coordinates and uses no transverse profile constraint.

Inversion gives $E(K)=E(-K)$. Quarter-turn symmetry in XY and W reflection force the Hessian at zero to be diagonal with X and Y entries equal. Write its entries as $a_x,a_y,a_w$. They are the inverse effective masses with unit lattice spacing and Planck constant. For positive entries, the local count of center momenta per base site and label with energy within δ above rest is
$$
N_{\mathrm{local}}(\delta)\sim\frac{(2\delta)^{3/2}}{6\pi^2\sqrt{a_xa_ya_w}} .
$$
This follows from the volume of the ellipsoid given by the quadratic expansion. We count the neighborhood of K = 0 and leave possible other band extrema outside this statement. These coefficients refer to the first-order bound level. They do not use a squared-frequency reinterpretation or imply relativistic propagation.

## Why rest energies cannot determine mobility

At K = 0 write the positive-sign hopping as $(1+\epsilon)A+(1-\epsilon)D$, where A uses forward phases $\exp[i(-Bd_y,Bd_x,0)_j/2]$ and D uses their conjugates. Corresponding backward phases are inverse. Each directed shift in A commutes with each directed shift in D because the cross phase changes are equal for the two orders. Both operators send the contact vector o to the same sum of six neighbors. Therefore they agree on all $A^n o$. Every contact moment of the hopping is independent of ε, and so is the contact resolvent below the band. The rank-one equation determining the rest energy is identical for every imbalance. This argument is exact in infinite volume. A finite Dirichlet truncation can spoil commutation at its boundary.

When $\epsilon=1$, each momentum dependence is the pure phase $\exp(iK_j/2)$ multiplying a hopping. The relative rephasing $g(d)=\exp(-iK\cdot d/2)g_0(d)$ removes it. Hence every K has the same energy and all inverse masses vanish. In this limit the particle with hopping zero stays at its own site. The limit gives a useful counterexample to inferring mobility from the rest energy or binding probability.

## Binding, anisotropy and readout

Two-step hopping paths give the second moment
$$
M_2=4\sum_j[1+\epsilon^2+(1-\epsilon^2)\cos K_j].
$$
For U large the isolated energy is $-U-M_2/U+O(U^{-3})$. Odd-return terms vanish by parity, and the norm bound permits momentum differentiation of the convergent expansion at large U. Thus every mobile inverse mass starts at $4(1-\epsilon^2)/U$. At rest the fourth-order splitting from the neutral branch is
$$
E_r(0)-E_0(0)=128(1-\cos B)/U^3+O(U^{-5}).
$$
The phase dependence comes from two orderings to each XY corner in the squared norm of the two-step vector. Their amplitudes sum to $8\cos(B/2)$ at equal hopping. Rest-energy independence extends this result to the other imbalances. At any fixed mobile imbalance the signal divided by inverse mass falls as $U^{-2}$. A global change of time units cannot remove that relative loss.

At r = 1 and $\epsilon=0.5$, increasing U from 16 to 256 changes the X inverse mass from 0.205253 to 0.01172259 and W from 0.207835 to 0.01172304. Their fractional mismatch falls from 1.242% to 0.003886%. The smallest gap between the seven unsigned rest energies falls from 0.004028 to $1.0222\times10^{-6}$. Dividing this gap by the W inverse mass gives 0.01938 and 0.00008720. The directional mismatch depends on label. At U = 16 it reaches 12.93% over the full mobile scan.

We also measure an oriented momentum-space phase by multiplying normalized-state overlaps around the diamond with successive vertices $(s,0),(0,s),(-s,0),(0,-s)$ at zero W momentum. Divide the argument by the area $2s^2$. This phase convention is that of round33/pair. At $\epsilon=0.5$ and r = 1 the extrapolated curvature falls in magnitude from $9.137\times10^{-4}$ to $7.002\times10^{-9}$ over the same binding range. Reversing r reverses its sign, while the rest energy cannot distinguish the two signs. Equal hopping gives zero oriented phase in this test. The two constituent charges still cancel exactly on every common spatial rectangle. Reading this different phase would require controlled changes of momentum and a phase reference. The calculation does not include such apparatus.

## Numerical checks

The C++17 program adapts the relative Hamiltonian solver from round33/pair. It iterates the negative Hamiltonian with contact amplitude fixed to one, normalizes and evaluates velocity by the expectation of the exact Hamiltonian derivative. For each of U = 16, 32, 64, 128 and 256, use labels 0 through 6, imbalances 0, 0.5 and 1, and a sign control r = −1 at 0.5. Relative cube half-widths are 11, 8, 7, 6 and 5 respectively. The largest residual including the first exterior shell was below $5.6\times10^{-8}$. Increasing the first two half-widths to 14 and 11 for r = 1 and imbalance 0.5 changed the reported shifts, curvatures and inverse masses by less than $10^{-13}$. These checks are numerical rather than interval certificates for all branches.

For each axis estimate the derivative of velocity by $v_j(se_j)/s$ at steps 0.04, 0.02 and 0.01. Use Richardson extrapolation of successive pairs to remove the leading squared-step error. The two estimates for inverse masses and geometric curvature differ by at most $1.1\times10^{-9}$ in absolute units. Across the 70 mobile cases the smallest inverse mass was 0.011716. Rest shifts agree across all three imbalances within $10^{-11}$. The off-axis prediction uses an unfit momentum $(0.6s,-0.8s,s)$. Its worst relative discrepancy from the quadratic energy prediction falls from 0.0001165 through 0.00002912 to 0.00000728 over the three steps. This checks a second observable and a different direction using the same eigensolver.

Run python3 run.py with bound.cpp and a C++17 compiler in the same directory. The file results.json contains individual rows and r = 1 summaries. In each row shift means $-E(0)-U$, dos is the leading local-count coefficient and berry is the oriented overlap phase per unit area. The numerical rerun reproduced the output byte for byte.

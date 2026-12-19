# Kicked cores and two-source encounters

The localized solution resists a small directional kick indefinitely. In a broader finite scan the dominant site often changed, yet no concentrated peak traveled four net horizontal steps over any twelve consecutive frames. Two launched sources interact. We have no evidence here for scattering of traveling particles.

## Rule and launch

Use the round 4 scalar rule on the integer Heisenberg group with four neighbors $(x\pm1,y,z)$ and $(x,y\pm1,z\pm x)$, the latter signs matched. With adjacency $A$, write $L=4I-A$. The update is
$$
u_{t+1}+u_{t-1}=2u_t-(Lu_t+F(u_t))/4.
$$
Use the odd extension of $F(r)=0$ through $0.31$, $6r+1.474/2$ on $[0.42,0.58]$, and $6r+1.474$ from $0.84$ upward, with linear interpolation across both gaps. Launch
$$
u_0=0.5455\delta_e,\qquad u_1=u_0+\kappa(\delta_X-\delta_{X^{-1}}).
$$
This is an antisymmetric second-frame disturbance along the first generator. The rule supplies no preferred direction or external pin.

## Infinite-group obstruction to small kicks

The round 4 single-site theorem gives a kick-free solution with center magnitude above $0.425$ and exterior below $0.25$. Add the free solution $w_0=0$, $w_1=\kappa f$ with $f=\delta_X-\delta_{X^{-1}}$. Reflection $(x,y,z)\mapsto(-x,y,-z)$ commutes with the graph Laplacian and makes $w$ odd, so the kick contributes exactly zero at the center.

For any test vector $v$, the length-two path through the origin gives $|\langle f,v\rangle|^2\le2\langle v,Lv\rangle$ by Cauchy–Schwarz. Equivalently $\|L^{-1/2}f\|\le\sqrt2$ by extending the resulting bounded functional on the range of $L^{1/2}$. Let $\Omega=\arccos(I-L/8)$. Since $0\le L\le8I$, $\sin^2\Omega=L(16I-L)/64\ge L/8$. Thus
$$
\|w_t\|=\|\kappa\sin(t\Omega)(\sin\Omega)^{-1}f\|\le4|\kappa|.
$$
For $|\kappa|\le0.014$, exterior magnitudes stay below $0.306$. There the onsite term remains zero, and at the center it is unchanged. The superposition therefore solves the nonlinear update exactly for every tick. The unique peak stays fixed. The kick itself can spread.

## Motion scan

Run **python3 run.py** with standard Python and a C++17 compiler. The embedded C++ source is compiled in a temporary directory. Direct updates on finite quotients modulo $n=13,23,31$ use $\kappa=j/16$ for $-16\le j\le16$ plus $0.014$ through tick 128. The quotients can wrap and recur. Late large-amplitude trajectories can be sensitive to arithmetic.

At each tick use the site maximizing $m_t=u_{t-1}^2+u_t^2$ with ties broken by lowest array index $(xn+y)n+z$ in nonnegative residues. Core denotes the fraction of total $m_t$ within graph radius one of this peak. Gain denotes total $m_t$ divided by its initial value. These are displacement diagnostics. Gain does not measure conserved energy.

A candidate transport event requires 12 consecutive ticks with core at least 50%, gain at most 16, a peak that stays or takes one generator step per tick, and at least four net signed $X$ steps after unwrapping. The window and thresholds operationalize sustained motion along the kick axis. They can miss slower drift, off-axis transport, competing maxima, and packets wider than the chosen core. The output also records the best displacement without a gain limit.

| $n$ | Peak ever off-site | Gain above 16 | Maximum qualifying displacement before four-step cutoff | Events |
|---:|---:|---:|---:|---:|
| 13 | 26/34 | 18/34 | 2 | 0 |
| 23 | 26/34 | 14/34 | 2 | 0 |
| 31 | 26/34 | 18/34 | 2 | 0 |

Removing the gain ceiling gives the same maximum of two on every size. An imposed translating delta moving one step every two ticks passes on all sizes. This is a diagnostic calibration only. At $n=31$, free evolution at kick $0.5$ had a displaced peak on 117 ticks but only 0.68% mean peak core over ticks 97–128. The nonlinear case at the same kick retained 74.69% mean peak core and 60.45% mean launch-site ball fraction, with gain reaching 20.22. Large peaks alone cannot distinguish motion, local amplification and dispersal.

## Two-source test

Place the launches at $X^{-3}$ and $X^3$ with opposite kick directions, the positive disturbance pointing inward before applying a relative sign $\sigma=\pm1$ to the entire right launch. For each size and $\kappa=0,0.014,0.125,0.25,0.5,1$, evolve the pair $U$ and each isolated launch $l,r$ independently. Measure the maximum over ticks 1–96 of $\|U_t-l_t-r_t\|_2$ divided by the initial pair two-frame norm. The first crossing uses tolerance $10^{-10}$. A free control at kick $0.5$ stays below tolerance on every size and sign.

| $n=31$ kick | Relative sign | First defect | Max defect | Max pair gain | Source balls ticks 65–96 |
|---:|---:|---:|---:|---:|---:|
| 0 | + | 8 | 0.0170 | 2.31 | 96.70% |
| 0.014 | + | 7 | 0.0187 | 2.31 | 96.63% |
| 0.125 | + | 7 | 0.0393 | 2.31 | 91.69% |
| 0.5 | + | 7 | 6.1005 | 56.09 | 69.56% |
| 0.5 | − | 7 | 5.2505 | 34.58 | 66.88% |

The last column averages the combined fraction in the two radius-one balls at the original sites. The minus sign forces an exact node at the midpoint by reflection and oddness, even though superposition fails away from it. Small disturbances couple two pinned cores via their radiated fields. The largest defects coincide with strong amplification in the displayed large-kick runs. A genuine particle collision claim would additionally require identifiable moving inputs and tracked outgoing cores.

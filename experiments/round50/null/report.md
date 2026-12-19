# Does averaging many weak sources recover a common frequency shift?

**The measured effect shrinks, but its dependence on probe momentum persists.** With one-sign sources the best common fractional change of the full squared frequencies leaves 42.14% of the induced force norm unexplained in the weak-source limit through 48 ticks. This holds for every placement of the active sites at the stated density. Even allowing a different complex multiplier on every tick cannot improve the bound. Balanced positive and negative sources give a smaller absolute signal, with a similar relative discrepancy in the sampled ensembles.

The bound concerns a specific common-rate hypothesis. A model with separate time and spatial scale factors can accommodate an additive mass term. No general impossibility of gravity follows.

## Preparation and independent probes

The three visible periodic coordinates X,Y,W have length L. A Y step also advances an internal residue z by the current x modulo five. Both orientations of the three steps form the six links. With $\tau=0.2$ and $\delta_t^2 u=(u_{t+1}-2u_t+u_{t-1})/\tau^2$, use
$$
\delta_t^2 U=\Delta_G U-U+0.1 U\log U^2,
\qquad \delta_t^2 v_j=\Delta_G v_j-sv_j,\quad s=0.8-0.1\log U^2 .
$$
The latter is the infinitesimal wave on that evolving source history. Every site starts at 0.5 on the old slice. At tick zero add $a\eta$ on the current slice. Ten percent of sites are active. Their entries of $\eta$ are either all +1 or equally divided between +1 and −1. Other entries are zero. Place them individually or in complete $2\times2\times2$ blocks including all five residues. Use three seed values, paired across amplitudes and preparations.

The old slice is constant, so the two-slice energy diagnostic has local excess
$$
e(d)=\tfrac12[25d^2+0.5d+V(0.5+d)-V(0.5)],\quad V(u)=0.05u^2(1-\log u^2),\quad d=a\eta.
$$
Total energy and the local energy histogram coincide between arrangements at fixed size, sign class and amplitude. Changing amplitude or sign class changes the energy. The explicit rule supplies no assumed exact conservation of this diagnostic.

For $L=40,80,160,240$ evolve $a=0.15,0.015,0.0015,0.00015$. The largest system has 69,120,000 sites and 6,912,000 active. Through tick 48 a radius-48 neighborhood on the two largest boxes cannot meet its own base-coordinate image. The internal cycle is always finite. Each launch carries three independent infinitesimal plane waves $E_j=\exp(ik_j W)$ with
$$
k_j=\pi/10,\ 2\pi/5,\ 4\pi/5,\qquad K_j=4\sin^2(k_j/2).
$$
These are three distinct Fourier lines. They do not sample entire bands or separate internal sectors. Let B be the uniform source-free background and $r=0.8-0.1\log B^2$. Initialize $v_j(0)=E_j$ and $v_j(-1)=E_j\exp[-2i\arcsin(0.1\sqrt{r_0+K_j})]$.

## A bound on common scaling

Write $q_j=\langle E_j^* v_j\rangle$ for the spatial projection, and define
$$
H_j=(r+K_j)q_j,\qquad
D_j=\langle E_j^*(s-r)v_j\rangle=-\delta_t^2 q_j-H_j.
$$
The equality follows because the symmetric graph Laplacian has eigenvector $E_j$ with eigenvalue $-K_j$. We compute the product directly and check it by differencing q. Over T ticks from 0 through $T-1$ define signal $S=\|D\|/\|H\|$, with Euclidean norms over time and probes. For a common fractional change of squared frequencies, the induced term must equal $f_t H_j$. The optimum at each tick and its relative leftover are
$$
f_t=\frac{\sum_j H_j^*D_j}{\sum_j|H_j|^2},\qquad
R=\frac{\|D-f H\|}{\|D\|}.
$$
Allowing complex f makes this a lower bound for real factors too. The fit uses the observed q at each tick. R is a fraction of the **induced force norm**, not a fractional error in the whole propagating field.

At tick zero every mode has unit modulus. D is the same nonzero scalar in all three channels for any of these positive amplitudes and either sign class. With $c_j=r_0+K_j$ the exact bound is
$$
R_1=\sqrt{1-\frac{(\sum c_j)^2}{3\sum c_j^2}}=0.48284808.
$$
For the finite-amplitude suite the lowest R across all 192 seeded nonzero launches and all three observation windows of 12, 24 and 48 ticks was 0.41134. The minimum coherent fraction $|q_j|^2/\langle|v_j|^2\rangle$ exceeded 0.9698 throughout. Sample minima do not imply global bounds for all possible source patterns.

## Why the one-sign limit is independent of volume

At fixed finite time expand $U=B+aF+a^2G+\cdots$. Along the tested uniform trajectory B never reaches zero. The first variation satisfies $\delta_t^2 F=(\Delta_G-r)F$. Hence the spatial mean obeys $\delta_t^2\bar F=-r\bar F$ with initial values 0 and 0.1 for every one-sign arrangement. Write the free probe as $Q_j E_j$. Then
$$
D_j=a(-0.2\bar F/B)Q_j+O(a^2),\qquad H_j=(r+K_j)Q_j+O(a).
$$
Only scalar recurrences remain. Through 48 ticks they give $S/a\to0.31809961$ and $R\to0.42143935$. These limits hold at fixed finite horizon and fixed admissible volume. The coefficient is identical across volumes. No uniform control for arbitrary late times is assumed.

At the weakest finite amplitude on side 240 the three-placement average for individual sites gives $S=4.768\times10^{-5}$ and $R=0.42146$. Fitting only the lowest momentum then predicting the upper two gives relative induced-force error 1.713. The spatial mean additive prediction $(\bar s-r)q_j$ gives error $6.13\times10^{-6}$. A two-parameter change $(A_t+B_tK_j)q_j$ inferred from the lower pair predicts the high line within $9.67\times10^{-6}$. That last model permits a spatial scale to change independently. In a dispersion relation $N^2(r+K/A^2)$, taking $N=A$ holds the coefficient of K fixed and permits the additive response.

## Balanced sources and the second variation

For balanced sources $\bar F=0$, so the first-order force vanishes. To check the much smaller signal independently of subtraction, a second set of CUDA runs propagated
$$
\delta_t^2 G=(\Delta_G-r)G+0.1F^2/B,\quad
s_1=-0.2F/B,\quad s_2=-0.2G/B+0.1F^2/B^2,
$$
$$
\delta_t^2 W_j=(\Delta_G-r)W_j-s_1 Q_j E_j.
$$
Here G and the first probe variation $W_j$ have zero initial data. The limiting force divided by $a^2$ is $\langle E_j^*(s_2 Q_j E_j+s_1 W_j)\rangle$. This includes correlations between scattered waves and the source.

At side 240, averaging the three projected histories before computing the ratios gives $S/a^2\to2.5793$ for individual sites and 4.4351 for blocks. R approaches 0.41316 and 0.41422. The two preparations have identical initial energy at each matched amplitude, yet clustering raises the leading force norm by about 72%. The direct finite-amplitude force at $a=0.00015$ agrees with the quadratic prediction within $3.1\times10^{-5}$ relative error for these two ensembles. The additive approximation has limiting relative errors 0.00559 and 0.01249. Correlations remain relevant at this order.

## Checks and reproduction

The design in `preregister.md` preceded the main runs. The analytic second-variation extension is described in `second-order-plan.md`. Local hash files record both. The independent CPU calculation on side 40, seed one, both sign classes at amplitude 0.15 for individual sites agrees with the GPU complex projections within $4.49\times10^{-12}$ and direct induced forces within $2.22\times10^{-14}$. The maximum discrepancy with the differenced identity in the finite suite was below $10^{-12}$. The zero-source direct force was zero. The signal-normalized residual is undefined for an exact null and excluded in that case.

Run `python3 run.py` using `raw.txt`, `second.txt` and `control.txt` to regenerate `results.json`. Two analyses produced identical files. For fresh GPU trajectories use `sh launch.sh` and `sh second.sh` on the assigned cloudml environment. These scripts restrict CUDA to device index 2 and build in unique temporary directories. The independent local control command is `c++ -std=c++17 -O3 -ffp-contract=off control.cpp -o control && ./control >control.txt`. The raw trajectories store projections and scalar moments, with no compression of the spatial domain during evolution.

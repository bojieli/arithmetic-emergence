# A geometric obstruction to a sharp integer readout, and an exact finite-time control

**Finding.** The reference pump with flattened energies transports a mean of three cells in the adiabatic limit, but the probability of observing the target cell is only 0.0685. Simply slowing down cannot fix this limit. A second path with the same topological integer gives unit target probability at explicit finite periods. Its accuracy depends on the drive.

## What actually determines translation?

Use an infinite periodic lattice, Fourier convention $e^{ikx}$, and a smooth normalized periodic spinor $u(k)$ with uniform momentum weight. A cycle without band leakage multiplies $u(k)$ by a phase $W(k)$ of modulus one. Its phase includes both geometric and dynamical contributions. With $C=-\mathrm{wind}(W)$, write

$$
W(k)=e^{-i C k+i r(k)},\qquad r(k+2\pi)=r(k).
$$

In momentum space the cell operator is $i\partial_k$. Acting on $W^N u$ adds the scalar $N(C-r')$ inside that phase. Integration gives mean displacement $NC$. Two stronger tests follow, with brackets denoting a uniform momentum average.

$$
F_N=|\langle e^{iN r}\rangle|^2,\qquad
\mathrm{Var}_N(X)=\mathrm{Var}_0(X)+N^2\langle (r')^2\rangle-2N\langle (A-\langle A\rangle) r'\rangle,
\quad A=i u^\dagger\partial_k u .
$$

The first identity is squared overlap with a translated copy of the initial packet. The second follows by taking the squared norm of its centered position derivative. Equality $F_N=1$ at any positive integer N requires constant $e^{iNr}$ almost everywhere by equality in the triangle inequality. For continuous r on the circle this forces constant r. Otherwise the leading variance term grows quadratically. This argument assumes repeated transport in the same band, no boundary wrap, and no dephasing. Discrete momentum samples alone cannot rule out finer phase variation.

**Cell probability** $P_N=\|\langle e^{ikNC}W^Nu\rangle\|^2$ measures landing at a given cell, irrespective of the internal orbital. It generally differs from $F_N$ because the initial packet already spans multiple cells. They coincide for the control here because the translated target has support on B alone and every contribution reaching the furthest right site ends on B. For leaky dynamics the code computes both observables directly from the evolved spinor.

## Independent test of the reference pump

The normalized reference vector is proportional to $(1+d+(1-d)\cos k,(1-d)\sin k,1.2\sin\theta)$ where $d=0.6\cos\theta$. At the start, $u=(-n_x+i n_y,1)/\sqrt{2}$ is the lower eigenvector. Two methods share the Hamiltonian only. The geometric calculation projects onto the instantaneous lower band at each successive sample and normalizes. This converges to parallel transport and intentionally removes all dynamical phase. The finite-time calculation uses fourth-order Runge–Kutta on the two component Schrödinger equation, with no renormalization. Neither method uses an expected answer during propagation.

|Path and period|Cycles|Mean|Fidelity to translated packet|Target probability|Position SD|
|---|---:|---:|---:|---:|---:|
|Reference, geometric|1|1.0000|0.54981|0.63247|0.7025|
|Reference, geometric|3|3.0000|0.08937|0.06847|2.2723|
|Reference, T=80|3|2.9983|0.08909|0.06823|2.2732|
|Control, geometric|3|3.0000|1|1|0|
|Control, T=80|3|2.9831|0.99516|0.99516|0.2697|
|Control, first resonance|3|3.0000|1|1|0|
|Control, period +5% from first resonance|3|2.9333|0.98068|0.98068|0.5323|

The discrete root mean square of the geometric phase slope residual was 0.787 for the reference at 256 momenta, and below $10^{-11}$ for the control. The reference result is specific to this path. Previous research discusses [dispersion suppression in Thouless pumps](https://arxiv.org/abs/1902.00638) and [rapid-cycle designs](https://arxiv.org/abs/2104.02751). These are context for our calculation. No priority claim is intended.

## An exactly solvable nearest-neighbor alternative

Let $H=\mathbf n\cdot\boldsymbol\sigma$, energies ±1, $\hbar=1$. Set $\omega=2\pi/T$. Write the unit vector using polar angle $\alpha$ and azimuth $\phi$. Go from north to south at $\alpha=\omega t$, $\phi=0$, then south to north at $\alpha=2\pi-\omega t$, $\phi=-k$. Although the azimuth changes at the pole, the Hamiltonian is continuous and piecewise smooth. Its off-diagonal entry is independent of k in the first half and proportional to $e^{ik}$ in the second. The first half sweeps no oriented area. The second covers the sphere once with negative orientation in $(k,t)$, yielding $C=1$ in the reference sign convention.

For fixed azimuth put $R=\exp[-i\alpha(-\sin\phi\,\sigma_x+\cos\phi\,\sigma_y)/2]$. Then $H=R\sigma_z R^\dagger$. In the rotating frame each segment has constant Hamiltonian $\sigma_z-(\dot\alpha/2)(-\sin\phi\,\sigma_x+\cos\phi\,\sigma_y)$ with eigenfrequencies $\pm\Omega$, $\Omega=\sqrt{1+(\pi/T)^2}$. At

$$
T_m=\pi\sqrt{4m^2-1},\quad m=1,2,\ldots,
$$

each rotating-frame half-cycle propagator is $(-1)^m I$. Restoring the segment endpoint frames sends B to $e^{-ik}B$ and A to $e^{ik}A$ exactly. The full unitary has opposite shifts in its two sublattices. This resolves the single-particle readout problem only for a prepared sublattice. This control changes the path and the initial orbital relative to the reference. Fidelity is defined relative to each path's own initial packet.

Away from resonance the probability to miss the desired orbital flip in a half-cycle is $q=\pi^2\sin^2(\sqrt{T^2+\pi^2}/2)/(T^2+\pi^2)$ from the rotating-frame off-diagonal transition. Exactly one intercell move is possible per cycle. Reaching the rightmost cell N starting on B requires every one of the $2N$ flips. Thus $P_N=(1-q)^{2N}$ exactly before wraparound. For $T=T_m(1+\epsilon)$ this gives $q=(\pi^2/4)(1-1/(4m^2))^2\epsilon^2+O(\epsilon^3)$ for fixed m, allowing an independent timing test. At fixed nonresonant period $P_N$ decays exponentially even though the adiabatic Chern number stays constant.

**Experimental discriminator.** Prepare B in a centered cell, calibrate the energy scale independently, and scan periods near $\pi\sqrt{3}$ and $\pi\sqrt{15}$. Compare target occupancy after one and three cycles with the above prediction, without fitting the period from the output. Reversing azimuth reverses the selected direction. Starting on A reverses it at resonance. A simple example is a +5% error around the first resonance. It predicts 0.99352 after one cycle and 0.98068 after three in the ideal coherent model. Loss, disorder, finite switching time, and calibration uncertainty need separate characterization. No experimental data were collected.

## Reproduction

Run the following from this directory with C++17 and standard Python.

    clang++ -std=c++17 -O3 wave.cpp -o wave
    ./wave > wave.csv
    python3 check.py

In wave.csv design 0 is the reference and 1 the alternative. T=0 denotes the separate geometric projection calculation, never instantaneous evolution. The two grids use (128 momenta, 4096 steps) and (256, 8192). All 72 records retain the signed norm drift from the spinor integrator through mass and maximum absolute drift. The largest change in mean, fidelity or target probability across the two grids was below $1.1\times10^{-7}$ and the largest absolute discrepancy with the exact target prediction below $10^{-8}$. This is numerical consistency, not a certified global error estimate. Tiny negative leakage or nonzero ideal widths are roundoff effects.

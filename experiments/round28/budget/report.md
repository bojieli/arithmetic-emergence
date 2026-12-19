# How much energy reaches the end of a resonant chain?

At time 1280 the output carries **3.13% of the initial rotating-frame excess** in a quadratic expansion about the uniform background. Relative to the full laboratory energy, its laboratory quadratic energy is just **0.0277%**. Both figures refer to energy present in the field. An experiment with a coupled load would be needed to measure extractable work.

## Field and launch

Use the continuum torus tuned in round 27. The two spatial fundamental wavenumbers are $h=0.6295882304218697$ and $q=0.8651534144943511$. The complex scalar equation is $u_{tt}=\Delta u-(1.2-0.1\log|u|^2)u$. Write $p=u_t$, $\Omega=\sqrt{1.2}$, and $D_k=(rh)^2+(jq)^2$ for index $k=(r,j)$. The desired sequence is

$$
A=(1,1),\quad B=(3,-1),\quad C=(2,3),\quad I=A+B=(4,0),\quad F=I+C=(6,3).
$$

For each nonzero input take $\nu_k=\sqrt{D_k+2.3-\sqrt{5.29+4.8D_k}}$ and $v_k=0.1/(D_k-\nu_k^2+2\Omega\nu_k-0.1)$. Initialize the field and its derivative from

$$
e^{i\Omega t}\left[1+0.03\sum_{k=A,B,C}(X_k+v_k\overline X_k)\right],
\qquad X_k=e^{i(rhz+jqx+\nu_k t)} .
$$

These parameters give $\nu_A+\nu_B=\nu_I$ and $\nu_I+\nu_C=\nu_F$ to numerical precision. The uniform mode evolves freely. All quoted mode energies group each label with its opposite.

## What should count as signal energy?

Use the round 27 normalization, spatial averages denoted by brackets, and $\rho=|u|^2$. The conserved laboratory energy and charge are

$$
E=\langle |p|^2+|\nabla u|^2+1.2\rho\rangle+V,
\quad V=0.1\langle\rho(1-\log\rho)\rangle,
\quad Q=2\langle\operatorname{Im}(\bar u p)\rangle.
$$

The uniform solution alone has $E=2.5$. The full launch has $E=2.53073632$. The uniform mode's quadratic laboratory term grows by 0.002001 over the run, almost exactly $\Omega$ times its charge gain. Subtracting only the initial background energy misses this exchange.

The conserved generator in the rotating frame, referenced to the uniform solution, is

$$
K=E-\Omega Q-0.1=\langle |p-i\Omega u|^2+|\nabla u|^2\rangle+V-0.1 .
$$

Initially $K=0.017141515$. Write the field as $e^{i\phi}(1+z)$ with $\phi$ the instantaneous uniform mode phase. Then $V-0.1=-0.05\langle(z+\bar z)^2\rangle+O(|z|^3)$. Using averaged Fourier coefficients $U_k,P_k,Z_k$, define the quadratic contribution

$$
H_k=|P_k-i\Omega U_k|^2+D_k|U_k|^2-0.05|Z_k+\overline{Z_{-k}}|^2.
$$

The sum over both signs is positive for each nonzero pair here because $D_k>0.2$. The uniform term can be negative. The exact remainder $K-\sum H_k$ stays below 0.000406% of initial K in magnitude at the sampled times of the matched run. This small net remainder does not uniquely allocate nonlinear energy among labels.

At time 640 the intermediate and output hold 5.56% and 0.252% of initial K. At 1280 those shares reach 14.51% and 3.132%. All labels outside the five pairs and uniform mode together hold 0.000399%. Keeping the entire interaction separate gives an output share of 3.141% using only the first two terms of $H_k$. In laboratory coordinates the output's quadratic term is 0.00070151, or 2.26% of the three inputs' initial quadratic terms. Moving $c\rho$ between the quadratic and interaction terms for $c=\pm0.6$ changes that last percentage to 2.18–2.35%.

## An independent balance prediction from the two stages

A resonant three-wave interaction with phase $\theta_A+\theta_B-\theta_I$ changes the two incoming canonical actions equally and the outgoing action oppositely, by Hamilton's equations for the phases. Add a second phase $\theta_I+\theta_C-\theta_F$. The resulting Manley–Rowe relations predict

$$
\Delta J_A=\Delta J_B=-(\Delta J_I+\Delta J_F),\qquad
\Delta J_C=-\Delta J_F .
$$

Estimate each action by the pair's quadratic rotating energy divided by its lower-branch frequency $\nu$. This approximation assumes lower-branch dominance. The numerical integrator evolves the full field without enforcing these relations.

The measured changes for A, B and C are −0.001672551, −0.001672567 and −0.000148881. The intermediate gains 0.001523688 and the final output gains 0.000148865. Across 65 samples the largest absolute residual among the three predicted equalities is $5.64\times10^{-8}$ or less. A direct A+B+C to F interaction could also obey these balances. Blocking tests help distinguish the routes.

## Controls and precision

* Projecting both signs of I out of each acceleration update leaves 9.20% of the positive F amplitude and 0.846% of the matched F pair energy. Projection changes the dynamics. Interference precludes reading the difference as an exact pathway fraction.
* Raising q by 1% and recomputing the launch leaves 0.0816% of the matched F energy. Omitting any one input reduces the final F share of its own initial K below $7\times10^{-27}$. With C absent the intermediate still gains 0.00170117 in estimated action.
* Doubling the spatial grid from 32 to 64 points per axis changes the output share by less than $10^{-12}$ in absolute fraction. Halving the time step from 1/32 to 1/64 changes 3.132% to 3.163%. Relative K drift is below $1.51\times10^{-6}$ across all runs. A small conservation error does not bound accumulated phase error.

Run `python3 run.py` with C++17. The code extends the round 27 Fourier collocation solver with velocity transforms and input masks. This is a diagnostic extension of the same solver. It uses fourth-order symmetric integration and records every 20 time units. JSON configuration entries give grid width, steps per unit time, q, h, amplitude, blocking flag, duration and the sum of $2^r$ over retained inputs. Each run stores initial, middle and final budgets and maximum sampled errors. The energy results are conditional on this tuned geometry, duration and preparation.

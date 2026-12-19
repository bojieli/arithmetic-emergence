# Can a passive load absorb energy from the sum output?

A load matched to the output took **0.0007462 units** of energy from the simulated field in 80 time units. Blocking the intermediate left 0.816% of that amount. A local patch took nearly as much energy from the pure rotating background as from the full chain. A local coupling between neighbors rejected the background, yet only about 5% of what it absorbed came from the desired output.

These measurements give the work done on an ideal dissipative load. They establish neither storage of useful energy nor the net efficiency of a machine. The model includes no cost for preparing the field, implementing the spatial filter or timing the switch.

## Closed evolution and launch

Repeat the round 28 continuum torus experiment with a complex field and velocity $p=u_t$. Before loading,

$$
u_{tt}=\Delta u-(1.2-0.1\log |u|^2)u.
$$

The fundamental wavenumbers are $h=0.6295882304218697$ and $q=0.8651534144943511$. An index $k=(r,j)$ has $D_k=(rh)^2+(jq)^2$. Use $\Omega=\sqrt{1.2}$, $\nu_k=\sqrt{D_k+2.3-\sqrt{5.29+4.8D_k}}$ and $v_k=0.1/(D_k-\nu_k^2+2\Omega\nu_k-0.1)$. Set the field and its velocity at time zero from the value and derivative of

$$
e^{i\Omega t}\left[1+0.03\sum_{k=A,B,C}(X_k+v_k\overline X_k)\right],
\qquad X_k=e^{i(rhz+jqx+\nu_k t)}.
$$

The inputs are $A=(1,1)$, $B=(3,-1)$ and $C=(2,3)$. Two tuned resonances pass through $I=A+B=(4,0)$ to $F=I+C=(6,3)$. The pump evolves freely. At the selected start time, clone the complete field and velocity so all loads and the unloaded reference begin from identical conditions.

## What the load measures

Switch on the force $-\gamma Mp$ for 80 units, with a positive semidefinite spatial operator M. For site averages denoted by brackets, $\rho=|u|^2$ and $\gamma\ge0$,

$$
E=\langle |p|^2+|\nabla u|^2+(1.3-0.1\log\rho)\rho\rangle,
\qquad \dot W=-\dot E=2\gamma\operatorname{Re}\langle\bar p Mp\rangle\ge0 .
$$

The load also removes signed charge $J$ from $Q=2\langle\operatorname{Im}(\bar u p)\rangle$. The corresponding decrease of rotating-frame excess $K=E-\Omega Q-0.1$ is $W-\Omega J$. Passivity constrains laboratory work W. It does not require this second quantity to be positive.

* **Selective load.** M projects onto both signs of F using a global spatial Fourier transform. It needs the output indices in advance.
* **Local patch.** At internal and axial angles $\theta,\eta$, multiply velocity by the fixed weight $\cos^8(\theta/2)\cos^8(\eta/2)$. Its peak is one and its spatial average is about 0.0748. It acts point by point, mixing Fourier labels. Its work has no unique positive decomposition by input label.
* **Local neighbor damping.** Use an array of dampers along the internal circle. At site s, $(Mp)_s=(2p_s-p_{s+1}-p_{s-1})/[4\sin^2(6\pi/N)]$. Each damper responds to neighboring velocity differences. The Fourier weight is $\sin^2(\pi r/N)/\sin^2(6\pi/N)$, zero for uniform motion and one for F. This local generator admits a positive modal work decomposition.

The patch and the two translation-invariant loads have different spatial coverage and coupling spectra. Their total work is not a comparison at equal hardware cost.

## Timing and disturbance

For $\gamma=0.05$ starting at 1280 the selective load removes $W=0.000746166$ and $J=0.000158685$. That is 0.0295% of initial laboratory energy. The corresponding excess removed is 0.000572335, or **3.34% of initial K**. The laboratory quadratic energy of the F pair, defined by summing $|P_k|^2+(1.2+D_k)|U_k|^2$ over both signs, starts at 0.000701506 and ends at 0.000023278. The load therefore receives more than the initial pair energy. The field supplies a further net 0.00006794 to the pair during loading under this quadratic convention.

At the same endpoint the unloaded F energy is 0.000860046. Only 2.71% of that remains with the selective load. The intermediate ends 1.18% above its unloaded value. The measurement changes the evolution.

Starting the same load at time 640 yields just 0.000066895. At 1280 the weaker setting 0.01 absorbs 0.000427701 and the stronger setting 0.2 absorbs 0.000720214. The middle setting wins among these three over this window. A stronger damper also reduces the motion that drives it.

## Background and pathway checks

The selective load takes zero from the pure pump and below $10^{-28}$ with C absent. Projecting both signs of I out of the acceleration throughout the run leaves work 0.000006089. This intervention changes the equation, so the residual does not identify a unique pathway share. We omit the patch in this blocked test because its spatial variation couples into the excluded modes and would require another projection to keep the constraint.

The patch absorbs 0.626515 with all inputs and 0.618698 from the pump alone. Their difference includes changes in dynamics across two launches. Even removing C leaves patch work 0.622116. The neighbor load absorbs zero from the uniform pump, 0.007999 without C and 0.014761 with all inputs. Of the latter, 0.0007291 comes from F. The rest is contamination from other modes. The intermediate falls to about 15.4% of its unloaded endpoint under neighbor damping.

## Numerical checks

Run `python3 run.py` with C++17. The code extends the round 28 spectral solver. It evolves each closed branch by fourth-order symmetric steps, with exact damping half steps on each side while the load is on. This splitting is second order during loading. For damping weight m and step size $\delta$, velocity is multiplied by $f=\exp(-\gamma m\delta/2)$ in the diagonal basis. Work is accumulated from $(1-f^2)|p|^2$ and signed charge removal from $2(1-f)\operatorname{Im}(\bar u p)$ in that basis with Parseval normalization. Checking final field energy and charge against these sums tests the combined integrator.

Starting from each switch, sampled absolute discrepancies in $E+W$ and $Q+J$ stay below $5\times10^{-8}$ and $10^{-12}$ respectively. The baseline uses 32 sites per axis and 32 time steps per unit. Halving the step for the entire run raises selective work to 0.000753713, about 1.01%. Doubling both grid widths changes selective work by less than one part per million. Neighbor damping changes its discrete spatial operator under refinement. Its total work falls to 0.014166 and the F share rises from 4.94% to 5.15%.

The JSON stores grid width, steps per unit time, q, h, amplitude, blocking flag, final switch time, input bit mask and extra branch flag. Trace load IDs 0 through 3 mean unloaded, selective, patch and neighbor damping respectively. The initial snapshot uses −1. Samples span the switch and every 20 time units afterward. Work is in normalized model units.

# Can the sum signal charge a reversible receiver?

A tuned oscillator stores **0.00079086 units of energy** after 74 time units of contact. Disconnecting it retains that energy. Leaving the coupling active for another 74 units returns about 98.6% of the stored energy to the field and interaction. The receiver needs the correct wavelength, direction, frequency and a timed switch.

## The source

The source is the doubly resonant torus of round 27. Use $p=u_t$, $\Omega=\sqrt{1.2}$ and the equation $u_{tt}=\Delta u-(1.2-0.1\log|u|^2)u$. An index $k=(r,j)$ has spatial wave $Y_k=e^{i(rhz+jqx)}$, where $h=0.6295882304218697$ and $q=0.8651534144943511$. Define

$$
D_k=(rh)^2+(jq)^2,\quad
\nu_k=\sqrt{D_k+2.3-\sqrt{5.29+4.8D_k}},\quad
v_k=0.1/(D_k-\nu_k^2+2\Omega\nu_k-0.1).
$$

Initialize the field and velocity from the value and time derivative of

$$
e^{i\Omega t}\left[1+0.03\sum_{k=A,B,C}(X_k+v_k\overline X_k)\right],
\qquad X_k=Y_ke^{i\nu_k t}.
$$

The inputs $A=(1,1)$, $B=(3,-1)$ and $C=(2,3)$ generate $I=(4,0)$ followed by $F=(6,3)$. Evolve to 1280 with no receiver, then begin the contact clock at zero.

## Conservative coupling and switch accounting

Let $U=\langle \overline Y_F u\rangle$ be the positive output coefficient, with brackets denoting spatial average. Couple an initially empty complex oscillator R, equivalent to two real quadratures, by adding $g R Y_F$ to the field acceleration and setting

$$
\ddot R=-\omega^2 R+gU,\qquad \omega=\Omega+\nu_F=4.701649635,\qquad g=0.2 .
$$

The receiver selects the signed Fourier index globally. It has no access to the other coefficients except through the field dynamics. For $\rho=|u|^2$ the conserved energy at fixed g is

$$
E_{\mathrm{tot}}=\underbrace{\langle |p|^2+|\nabla u|^2+(1.3-0.1\log\rho)\rho\rangle}_{E_{\mathrm{field}}}
+\underbrace{|\dot R|^2+\omega^2|R|^2}_{E_R}
+\underbrace{(-2g\operatorname{Re}(\bar R U))}_{C_{\mathrm{int}}} .
$$

The sum of the field and oscillator power equals minus the time derivative of the interaction energy. Total charge $Q+J=2\operatorname{Im}(\langle\bar u p\rangle+\bar R\dot R)$ is conserved. Turning on at zero R costs zero work. Turning off instantaneously at fixed coordinates and velocities costs the external switch $-C_{\mathrm{int}}$. Net energy removed from the field is therefore $E_R+C_{\mathrm{int}}$ evaluated just before disconnection. Stored energy itself is $E_R$.

For two isolated identical linear oscillators the normal frequencies are $\sqrt{\omega^2\pm g}$. Their phase difference reaches $\pi$ after 73.85 units. This supplies the approximate exchange time used to choose the integer cut at 74. In the nonlinear field, continued forcing and the partner mode modify this estimate.

## Storage and backflow

At 74, $E_R=0.000790856$ and $C_{\mathrm{int}}=+0.0000000691$. The ideal switch receives a small credit. Net field energy removed is 0.000790925, about 0.0313% of the initial laboratory energy. Accounting for transferred charge, the net excess removed is $E_R+C_{\mathrm{int}}-\Omega J=0.000606662$, or 3.54% of the initial $E_{\mathrm{field}}-\Omega Q-0.1$. The stored energy exceeds the initial positive F quadratic energy of 0.000701491 because the chain keeps feeding F during contact.

The largest sampled receiver energy while coupled is 0.000793564 at 77. At 148 it holds only 0.000010954. The F quadratic term $|P_F|^2+(1.2+D_F)|U|^2$ rebounds from 0.000002677 at 74 to 0.000698924 at 148. In the separate disconnection run the oscillator retains 0.000790856 through 148. An isolated ideal oscillator conserves this quantity analytically.

A separate control reverses both field and oscillator velocities at 74 with coupling still active. At 148 the root of the summed mean square field and velocity errors relative to the switch-on state with reversed velocities, plus oscillator squared errors under the same root, is $8.29\times10^{-14}$. This tests the reversible numerical dynamics. Reversing every velocity requires external intervention.

## Controls and numerical precision

* At the common cut, raising receiver frequency by 1% leaves 24.2% of tuned storage. Raising it by 5% leaves 1.01%. The first detuned case later reaches 0.000368 by 148. Detuning changes the exchange time as well as the amount stored.
* Keeping the same frequency and changing only the index to $(6,-3)$ leaves less than $3\times10^{-16}$ energy at 74. Removing C or using only the uniform pump leaves less than $10^{-28}$. Projecting both signs of I out of every field acceleration leaves 0.803% of tuned storage.
* Halving the coupling gives 0.00038847 at 74 and 0.00088889 at 148. The field continues to evolve while the receiver waits. This comparison does not optimize coupling.
* A 32 by 32 Fourier collocation grid and 32 steps per unit give the baseline. Doubling both grid widths changes storage at 74 by less than one part in $10^8$. Halving the time step throughout raises it to 0.000799016, about 1.03%. The largest sampled absolute energy discrepancy during contact, including switch work, stays below $10^{-8}$. Charge discrepancy stays below $10^{-12}$ after accounting for the deliberate sign reversal.

Run `python3 run.py` with C++17. The solver extends the round 29 field integrator with reciprocal coupling in every kick of a fourth-order symmetric composition. Energy and charge checks use integer samples. The JSON stores snapshots every 37 units and the largest sampled receiver energy in each trial. The configuration lists grid width, steps per unit, q, h, launch amplitude, blocking flag, preparation time, input mask and extra trials flag. The oscillator is an ideal storage degree of freedom added to the field. Delivering work to an external device, spatially local reception and the cost of constructing and controlling the receiver remain open.

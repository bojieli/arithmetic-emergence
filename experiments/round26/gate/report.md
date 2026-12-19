# Can a single nonlinear field be forced to use the intermediate sum?

**Yes at leading order, with a specially prepared four-site geometry.** On an ordinary ring, three signals can generate the desired output directly. On a square, put the first two inputs on one diagonal and the third on the other. Give opposite ends of each diagonal opposite signs. Reflection symmetry and local coupling now force the leading three-input response through the first pair's sum. Both cases use one complex field, one simultaneous launch per phase setting and no intermediate relaunch.

## What phase and translation symmetry can decide

Suppose inputs have additive character labels a, b and c, and a reference has label d. Each mixing event consumes one conjugate reference so its output label is $a+b-d$. Two events give $a+b+c-2d$, exactly the label of the simultaneous product of all inputs with two conjugate references. This argument applies component by component to cyclic translation, global phase and any additional commuting character labels. It includes twists that only change the characters. Those selection rules alone cannot distinguish the two routes. They need not compel a nonzero coefficient.

Here the direct coefficient is nonzero. Use the Gaussian reduction from round 25 with optional extra graph Laplacian G,

$$\ddot u=(Δ_p+G)u-(1.3-α\log|u|^2)u,\quad α=0.1,$$

where $Δ_p$ uses nearest neighbors at pitch $12/p$. Launch on a uniform unit background with $\dot u=iωu$, $ω=\sqrt{1.3}$. In the rotating frame $u=e^{iωt}(1+w)$ write $z=\bar w$. The w equation has inertial term $\ddot w+2iω\dot w$ and nonlinear source $αF$ with

$$F=(1+w)\log[(1+w)(1+z)]
=w+z+\tfrac12(w^2-z^2)+wz-w^3/6+z^3/3-wz^2/2+O(4).$$

Use waves $e_r(j)=\exp(2πirj/p)$ with labels 1, 4 and 2 and independent complex launch coefficients X, Y and Z. Measure the coefficient of XYZ in mode 7, treating conjugate launch coefficients as independent formal variables. Initially all positive first derivatives of z vanish. For $G=0$ the direct term gives $-αt^2/2+O(t^3)$ in the displacement. No intermediate can cancel this initial coefficient.

At time 1 for p of 48, its total complex response has magnitude 0.00503374. Eliminating the intermediate ±5 throughout changes the complex response by 2.26% of its magnitude. Blocking all intermediates ±5, ±3 and ±6 still leaves magnitude 0.00497751, or 98.88% of baseline. These are coherent amplitudes. Their magnitudes do not add like probabilities. Removing both the cubic source and all intermediates gives zero in the third-order equations.

## Why the square changes the result

Use the four-cycle with unit edge weights, equivalently two left vertices each connected to both right vertices. G sums neighbor differences. This is an added graph factor. The internal rotor and the onsite force are unchanged. In the order left pair then right pair, launch

$$w(0)=(1,-1,0,0)(X e_1+Y e_4)+(0,0,1,-1) Z e_2.$$

The two sign patterns are eigenvectors of G with eigenvalue −2. Each is odd under one exchange of opposite vertices and even under the other. Linearization around the uniform reference preserves each pattern, including in the conjugate equation. Their supports stay disjoint for all times.

1. At any vertex the product of one left and one right first-order signal vanishes. The direct local cubic source and the XZ and YZ quadratic sources therefore vanish identically.
2. The XY product has equal signs on the left and can propagate to the right. Its internal harmonic is 5. Its conjugate-field partner at positive phase order corresponds to physical harmonic −5.
3. The only remaining source at order XYZ is this even pair response mixing with the right input. It is odd on the right and has harmonic 7. Blocking both signs of 5 eliminates the entire third-order response. This proof uses onsite nonlinearity as well as the geometry. A nonlocal three-input interaction could bypass it.

A short-time check establishes a nonzero path. The XY coefficients of w and z on the left start at $±αt^2/2-iωαt^3/3+O(t^4)$, respectively. Two edges feed each right vertex, giving $±αt^4/12-iωαt^5/15+O(t^6)$. The opposite leading terms cancel in the final quadratic source, leaving the right odd displacement

$$[XYZ]w_{\mathrm{odd}}=-iωα^2t^7/315+O(t^8).$$

The reduced response solver gives 0.99891 times the predicted magnitude at time 0.025. At time 1 it gives $7.8265×10^{-6}$ for p of 48 and $7.6193×10^{-6}$ and $7.6062×10^{-6}$ at 192 and 768. Doubling the 160 Runge–Kutta steps changed the first result by less than three parts in a hundred million.

## Independent full-field test

A second solver evolves every site with centered time steps. It averages the complex right half-difference at mode 7 against the conjugated product of three input phases on a uniform K by K by K grid, then divides by $A^3$ for equal input magnitudes A. This extracts the desired leading coefficient as A decreases. At finite amplitude it also admits higher orders. For the intervention only, project ±5 out of the acceleration at every step. Neither mode is initially present. No intermediate projection or feedback is used during the ordinary launch.

* At $p=48$, $A=0.075$, $K=4$, 64 steps to time 1, the raw phase-selected amplitude fell from $3.292×10^{-9}$ to $5.258×10^{-14}$ under blocking, about 62,600-fold suppression. K of 5 gave the same conclusion. At $A=0.0375$ and 128 steps the unblocked normalized amplitude agreed with the reduced prediction within 0.08%. The smallest residuals approach roundoff.
* Extending to time 8 with 256 steps and $A=0.075$ raised the raw signal to $6.542×10^{-7}$. Blocking left $8.773×10^{-11}$, about 7,460-fold suppression. Longer interaction strengthened the desired response and increased relative leakage.
* Increasing just one edge weight to 1.3 broke both exchanges. At time 1 and $A=0.075$ blocking gave 1.35 times the unblocked amplitude. The formerly trapped modes could overlap and the competing contributions could interfere. Disconnecting all four edges gave a phase-selected signal below $10^{-30}$ in normalized units.
* For the ordinary ring at $A=0.0375$, 128 steps and K of 4 or 5, complex errors against the third-order calculation were below 0.05% across all blocking conditions. Without the reference, global phase symmetry suppresses the selected cubic order. The raw measured signal was below $2×10^{-18}$.

The square supplies a routing mechanism. The proof concerns the isolated cubic coefficient. Higher orders, arbitrary input amplitudes and general graphs are outside that guarantee. The phase-sensitive diagnostic still uses 64 launches at K of 4, known output label, symmetric preparation and a coherent reference. Nothing here generates the square itself, supplies gain or establishes a self-operating arithmetic circuit.

Run `python3 run.py` to regenerate `results.json`. It uses standard-library Python. The perturbative solvers integrate the two coupled rotating-frame equations through degree three with fourth-order Runge–Kutta. One enumerates all subsets of the inputs on the ring and the other keeps only the six allowed square sectors. The full-field solver uses the original logarithm with a squared-magnitude floor of $10^{-200}$ and a second-order start.

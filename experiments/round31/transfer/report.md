# Does the same field select a new sum without a target bin?

The largest new harmonic in the entire spectrum misses the desired three-input sum on all six selected launches. Giving the readout the combined axial tag, while leaving the internal answer unknown, recovers all six at time 640. Using the same three axial momenta across the six internal triples reduces that score to two. The receiver and the launch choices both matter.

## How the search is blinded

The decoder receives Fourier magnitudes at launch and readout. It masks every initially occupied pair of indices above $10^{-8}$, including the neutral pump and the conjugate sidebands. Otherwise one of the launched waves would usually win. It then ranks the remaining bins by amplitude. The unrestricted decoder scans both indices. The second decoder restricts the axial index to the sum of the three axial port tags and searches every internal harmonic. For all complete launches this axial index can also be inferred by summing the axial indices of the three largest initial lines below the pump. The code checks that equality. No internal inputs, intended internal sum or frequency matching scores enter the ranking. A score is correct when the top pair equals the full three-input sum. Amplitudes below $10^{-12}$ are discarded in storing spectra.

This is algorithmic blinding of the output ranking. The preparer knows which modes are supplied. The launch spectrum itself contains the operands, and the detector uses it only for masking and the axial cross-check. Selecting the axial tag is an extra external operation. This protocol does not establish an autonomous physical receiver.

## Same physical model for all launches

Keep the torus from round 27 with internal and axial fundamental wavenumbers $h=0.6295882304218697$, $q=0.8651534144943511$. Evolve $u_{tt}=\Delta u-(1.2-0.1\log|u|^2)u$. Initialize u and its velocity by the value and derivative at zero of
$$
e^{i\Omega t}\left[1+0.03\sum_{(r,j)}
(X_{rj}+v_{rj}\bar X_{rj})\right],\qquad
X_{rj}=e^{i(rhz+jqx+\nu t+\phi_{rj})}.
$$
Here $\Omega=\sqrt{1.2}$, $D=(rh)^2+(jq)^2$, $\nu=\sqrt{D+2.3-\sqrt{5.29+4.8D}}$ and $v_{rj}=0.1/(D-\nu^2+2\Omega\nu-0.1)$. A single seeded set of three phases per internal triple is shared across its controls. Every input uses its own dispersion.

The six settings include the exact root and five alternatives from the round 28 frequency search. A launch mismatch is the larger absolute frequency error over the first-pair and subsequent third-input resonance conditions. These cases were deliberately selected for their mismatches. They are not a random test of unseen integers.

|Internal inputs|Selected axial tags|Mismatch|Strongest new pair at 640|Rank of intended pair|Intended amplitude|Largest rival on same axial tag|
|---|---|---:|---|---:|---:|---:|
|1,3,2|1,−1,3|0|(4,0)|2|0.001132|0.00000460|
|1,3,11|1,−1,11|0.000645|(4,0)|2|0.000388|0.00000467|
|2,12,4|−1,5,6|0.001540|(14,4)|2|0.000110|0.000000309|
|1,8,10|−1,2,9|0.001743|(9,1)|2|0.000183|0.00000603|
|1,4,5|−2,0,2|0.008828|(1,2)|3|0.0000367|0.00000696|
|3,5,1|−1,3,−1|0.016001|(8,2)|3|0.0000961|0.0000145|

The first four global winners are precisely the first intermediates. In the first row the intermediate amplitude is 0.01035, about nine times the final amplitude. Resonant intermediate growth helps generate the output while making a global amplitude readout ambiguous. On the selected axial tag the smallest target-to-runner-up ratio is 5.27. All six selected launches also rank correctly on that tag at 160, 320 and 480. Those times are correlated observations of the same trajectories.

## What is supplied by the launch settings?

The fixed protocol gives all triples the original axial tags $(1,-1,3)$. A separate reassignment protocol gives each internal triple the next row's axial tags cyclically. This preserves the set of tags across launches. A missing-input control omits the third field but keeps the planned axial readout of the selected launch. It tests false firing at that port.

At time 640 we also tested an exploratory minimum amplitude of $10^{-5}$ for returning an answer, chosen after inspecting the initial selected and fixed sweeps. The threshold is a sensitivity illustration rather than a calibrated noise floor.

|Protocol|Correct top bin, unrestricted|Correct top bin, axial|Axial hits with threshold|Wrong answers with threshold|Abstentions|
|---|---:|---:|---:|---:|---:|
|Selected|0/6|6/6|6|0|0|
|Fixed|0/6|2/6|1|0|5|
|Cyclic reassignment|0/6|3/6|0|2|4|
|Third input removed|—|—|—|0|6|

For the fixed protocol the internal predictions at axial tag 3 are 6, 7, 28, 1, 0 and 9 on the standard grid, against 6, 15, 18, 19, 10 and 9. The cleanest warning comes from cyclic reassignment. Two wrong signals exceed the illustrative threshold, so intensity alone cannot certify an arithmetic answer. In the missing-input controls every nominal target magnitude lies below the storage cutoff. Even a successful tag receiver requires the operator to choose suitable input momenta, which can depend on the operands and the intended route.

## Numerics and limits

Run python3 run.py with a C++17 compiler. The script builds spectral.cpp in a temporary directory and launches four independent tasks at a time. The solver uses a square 64 by 64 Fourier grid, exact free oscillations and a fourth-order symmetric sequence of logarithmic kicks at time step 1/16. The logarithm is floored at squared magnitude $10^{-300}$. Nonlinear aliasing is possible. Energy and phase charge use the normalizations of round 27. Across 28 integrations the maximum sampled relative drifts are below $4.3\times10^{-12}$. Overlapping protocol settings reuse or reproduce the same field history.

For the selected outputs 15 and 18, doubling the grid changes the final amplitude by less than $3.2\times10^{-12}$, and halving the time step changes it by less than 0.003% relatively. The winning label is unchanged. In the weakest fixed-tag run for answer 18, grid doubling changes the winning competitor from 28 to −10. The desired amplitude remains close to $3.80\times10^{-8}$, still below the new rival's $4.08\times10^{-8}$. Both grids therefore return the wrong label without a threshold and abstain with one. The identity of that weak competitor is unresolved.

The JSON records the three phases, stage detunings, largest edge-band intensity, conservation diagnostics and the top three bins under each decoder, with target rank and amplitude scored afterwards. This test uses clean spectra and one phase draw per triple. It gives neither a population success probability nor a guarantee under measurement noise.

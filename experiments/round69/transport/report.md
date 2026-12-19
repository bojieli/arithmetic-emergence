# How much energy follows the product?

On the original impulse trial with nominal speed .35 and inputs a=2,b=1, the moving window contained at least 97.1% of the total field energy over thirteen sampled times from indices 240 to 300. It also contained at least 77.4% of the squared variation across counter labels, summing field and centered velocity. The share of the particular harmonic used to recover the product fell as low as 9.37%. All of these fractions use their own totals. Neither the general internal variation nor a measured energy concentration implies retention of a particular answer.

With two matched writes the minima in that case were 97.17%, 97.96% and 54.11%. However, the same two writes applied without a carrier could produce a much larger product signal near the observation point. The blank in this configuration had mean energy about 130 versus 45,141 in the written carrier. Its energy center moved at .194, versus .349 in the carrier. A localized product response can depend strongly on the preparation even when the total energy distribution barely changes.

## Independent observables

At site i take the centered velocity v and use

    E_i = v_i²/2 + u_i²(1.1−0.1 log u_i²)/2 + Σ_j K_ij (u_j−u_i)²/4.

With the ideal force the time derivative of the continuous-time site energy has bond contributions K_ij (u_j−u_i)(v_i+v_j)/2. We assign the negative of each forward contribution to its outgoing current. The axial current moment is their sum weighted by physical axial length, divided by total energy. A separate velocity comes from a linear fit of the circular center of energy. The current estimate makes no assumption of an exactly conserved lattice momentum. Numerical stepping and the logarithm floor limit precision.

The largest relative energy deviation from the first reading over 120 sampled times per trajectory was below .125%. The largest absolute discrepancy of mean current velocity and fitted center velocity was below .0040. The new runs matched 3,600 previously recorded pairs of global and moving product intensities to relative error below 4.2 × 10⁻¹¹. We used three representative inputs and generated explicit empty and unwritten controls, including duplicate neutral controls. The 13 times sample the interval more sparsely than the original 61 observations.

## Reproduction

Run python3 run.py then python3 figure.py. The analysis uses the R66 mesh, R67 transfer and R68 matched records for comparison. The raw fields are speed, kind (0 impulse or 1 matched), mode (0 written, 1 blank, 5 unwritten), a, observation index, predicted center, measured energy center, circular concentration, energy, current moment before normalization, counter variation, harmonic intensity and the final three local sums (energy, variation, intensity). The code uses the key mass for the minimum local energy fraction. This is not a gravitational mass measurement. The source generator uses the matched solver and meter.inc.

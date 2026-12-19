# Six repeated preparations isolate three inputs in a fixed square

This study widens the two-candidate readout from round 27 without adding a spatial direction. A separate study, tags, uses more sites to reduce the number of launches. Both use Fourier processing outside the field.

## Fixed operation

Use four sites arranged as a square, with a periodic internal field at each. Apply the nonlinear logarithmic equation of the diamond study with all four edge weights 0.5. Opposite sites on the left receive a unit reference plus and minus the first two waves. Opposite sites on the right receive the reference plus and minus a third wave. All initial velocities are $i\sqrt{1.3}$ times the displacement.

Take all ten choices $1≤a<b≤5$ for the first two labels and every $1≤c≤5$ for the third. Test four random phase draws per triple. For each draw, repeat the launch six times. Apply a common phase shift of 0, 120 or 240 degrees to all three inputs and for each setting repeat once with just the first input reversed. The detector subtracts the two right sites, divides by two and transforms along the internal circle. Subtract the reversed run from each normal run, then divide the sum of the three differences by six. Search the complex magnitudes across the complete internal Fourier spectrum. The decoder never receives the labels.

## Why the filter works

Reflection symmetry makes this detector odd in the third input and even under simultaneous reversal of the first two. Subtracting the first-input reversal makes the result odd in each of the three. At third order every input appears once, conjugated or unconjugated. The three common phases retain phase orders divisible by three. Thus only the all-positive and all-negative terms survive at this order. They carry opposite Fourier indices. Taking the smaller of the winning residue and its negative modulo the period recovers a magnitude if the true sum is below half a period. Resolving the sign requires an additional condition. Higher powers can pass the filter.

## What changed with time

At amplitude 0.1 and time one, all 200 cases give the correct magnitude. The largest Fourier component is at the *negative* of the desired index in every case. The median magnitude in the positive bin is only about four billionths. At time eight, the positive bin wins 200 of 200, with median magnitude about 0.00000091. One unprocessed launch and a two-launch reversal each give zero full-spectrum wins there. The original stronger launch at amplitude 0.45 and time 22.25 gives 197 of 200 after six launches. The stored hits field additionally restricts candidates to positive bins 3 through 14. The fields full and folded give the unrestricted and sign-insensitive counts.

As a diagnostic, we block the two signs of the intermediate on the *even* part of each opposite pair. This avoids removing the third input when c equals a+b. The median positive output then falls below the printed precision at amplitude 0.1 and time one. An argmax always returns some index even on a vanishing signal. No noise threshold is imposed. The time and amplitude comparisons are exploratory and the independent phases of the operands must be controllable.

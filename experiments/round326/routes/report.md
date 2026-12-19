# Where integer addition and multiplication enter a wave experiment

**Addition predicts which Fourier mode a product can generate. Multiplying every label by three preserves those sums while changing one measured amplitude by a factor of 22.7.** The field equation predicts these amplitude changes. The integer sums alone cannot.

## How the integers enter

On a ring of N sites, the wave $e_k(j)=\exp(2\pi i k j/N)$ has an integer label k. Multiplying two waves pointwise gives $e_k e_l=e_{k+l}$ with indices read modulo N. Any map of labels preserving this rule has the form $k\mapsto ak$. Applying first b and then a gives multiplier ab. Addition of labels and multiplication by composition are both exact in this representation.

Take input A at q and input B at $2q$. Consider the generated wave at $4q$. There are two obvious possibilities. The second wave can interact with itself, since $2+2=4$. The first and second can form a third wave, which can interact again with the first, since $1+3=4$. The actual field law also permits a direct fourth-order contribution.

![Two ways to generate the fourth harmonic and measured changes after tripling the labels](routes.png)

We varied the initial phase of A at twelve angles. This separates the terms with input products $B^2$, $A^2 B$ and $A^4$. We measured both the magnitude and phase of the emerging waves. Suppressing generation at an intermediate frequency tests which contribution follows which route. These interventions require spatially global changes to the force. The unmodified simulations evolve all frequencies.

## What the controls show

The [prospective design](protocol.md) used 80 conditions on two diagonal rings. Each condition contained twelve trajectories of 16,384 periods. The [recurrence](methods.md) predicted the complex histories before the direct nonlinear measurements.

* **Move one frequency.** Shifting the second input from $2q$ to $r=2q\pm1$ separated the three products into modes $2r$, $2q+r$ and $4q$. The largest response at either incorrect target was less than 0.0100% of the predicted peak for the right target. Deliberately reading $5q$ as $4q$ also gave less than 0.0070%.
* **Reverse direction.** Reflection preserved the responses to within 0.017% of the original peaks, as required by the spatial symmetry.
* **Triple the labels.** Both ring sizes are coprime to three. Tripling preserves addition and is invertible. On the lower-amplitude n32 trials the peak factors for the three products were 0.647, 1.212 and 4.989. On n48 they were 2.231, 7.328 and 22.697. The finite-grid predictions for the last three factors were 2.231, 7.328 and 22.695.
* **Scale the inputs.** We doubled A and quadrupled B so all three products increased sixteenfold. Across 30 unmasked comparisons the measured peak ratios ranged from 15.9995 to 16.0016.

All 60 unmasked and 104 of 120 intervened channel forecasts were resolved. All 164 resolved forecasts agreed to within 0.722% of their predicted peaks. The 16 unresolved histories concern $A^4$ after suppressing generation at $2q$. The small direct fourth-order force contribution is below this test's sensitivity. Of 120 masked-versus-unmasked contrasts, 64 were resolved and their largest error was 0.971% or less. The others do not establish the absence of a response. Scores count related observables of deterministic trajectories.

## How strongly do the two routes contribute?

A [formal low-frequency calculation](limit.md) predicts that the complex ratio of the $1+3$ contribution to the $2+2$ contribution approaches $91/27$ for both $A^2B$ and $A^4$. This holds for formal expansion coefficients, in a specified joint low-frequency and observation-time limit. It depends on the spatial force kernel.

The [additional endpoint test](ratios.md) recovered both route amplitudes by suppressing intermediate forcing. At base labels the two measured ratios on n32 at the smaller amplitude were $3.367+0.096i$ and $3.366+0.068i$, near the limiting real value 3.370. After tripling those labels, the ratios changed to $0.691+1.824i$ and $1.713+1.664i$. The finite-grid calculation accounted for these complex shifts. Across all 16 resolved endpoint ratio measurements the maximum relative complex error against the finite-grid prediction was below 0.079%.

## What the arithmetic constrains

The [symmetry analysis](theorem.md) proves that an exact fixed-time commutation with a nontrivial spatial dilation on sufficiently large rings forces a finite-range update to depend only on its own site, under explicit independence and locality assumptions. For this wave model, only identity and reflection preserve the complete one-tick rule among these multipliers. Even permitting the period count to scale by three fails to match the entire linear spectrum. Long waves can still give excellent approximate agreement.

The distinction is between the algebra of mode labels and the dynamics of their amplitudes. These experiments show how one can use the former to organize and test the latter. They do not show that spacetime is made of arithmetic or that natural light follows this model.

[Replay](replay.md) · Scored data (`results.json`) · Route ratios (`ratios.json`) · Vector figure (`routes.svg`)

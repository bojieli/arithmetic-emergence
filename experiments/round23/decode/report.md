# Recovering an integer from moving nonlinear pulses

Can an observer identify an internal winding without seeing the internal circle? Yes within a calibrated family and a bounded list of candidates. An unknown coupling creates a precise ambiguity.

## Field data

Use the circuit study's finite-difference solver, compact launch, logarithmic interaction and measurement of first return by the circular center of intensity. We reuse its C++ source. The original field has periodic boundaries and complex forward hopping $1+iρ n\sin(2πr/(12n^2))$ in units of the base hopping rate. The mesh spacing is $1/n$, ρ is 1/2, the time step is $1/(4n)$ and the target speed magnitude is 1/2. The clock is a single internal harmonic with two transverse Gaussian directions fixed. Higher modes can be unstable against disturbances excluded here. This is a conditional transport test.

For each n of 4, 8 and 16 and r from 0 to 11, run separate clockwise and counterclockwise pulses at circumferences 25, 27, 28 and 36. At lengths 30 and 32 use a matched untwisted reference instead. This gives 432 field evolutions. The initial phases agree within each pair. The observer gets only the phase difference at the two returns, the mesh, the coupling, the possible labels and the ring lengths. Preparing each pulse at the specified velocity uses the label. This is a readout experiment with a knowledgeable preparer. Returning to the launch point is determined from the whole intensity profile. A local detector alone would need a different trigger.

The decoder predicts for opposite directions

$$
Δ_L(r)=-2Ln\arctan[ρ n\sin(2πr/(12n^2))]\pmod{2π}.
$$

A matched reference removes the factor two. The decoder minimizes summed squared wrapped error between prediction and measurement. At fixed label the continuum phase in turns is $-Lr/12$ for the opposite directions. Thus lengths 27 and 28 give the residues modulo four and three up to sign. Both together determine the label modulo twelve. Length 36 erases the entire continuum signal for every integer. Apparent resolution there at finite spacing comes from the mesh. Floating-point tie breaking in a degenerate continuum book has no physical significance.

## What survives noise and what fails

At spacing 1/16, comparing opposite directions on length 25 alone recovers 12 of 12 labels with the mesh formula and 7 with its continuum limit. On lengths 27 and 28 together those results are 12 and 9. Under independent Gaussian noise of standard deviation 0.05 radians per phase, 200 repeats per label, calibrated recovery is 2,306 of 2,400 on length 25 and 2,400 on the pair. At 0.2 radians it falls to 1,258 and 2,370. Adding length 25 to the pair brings the latter to 2,399. Repeats are synthetic detector errors on the same field records, not new field configurations. We reused random seeds across designs. The multiple-length comparisons are exploratory. At spacing 1/4 even the noiseless calibrated single-ring test at length 25 confuses label 10 with 8.

The calibration control changes only the coupling used by the decoder. A one percent relative error of either sign leaves just six of twelve noiseless labels correct on lengths 27 and 28. Even arbitrarily many lengths at one mesh cannot distinguish two labels if ρ is freely adjustable to preserve $ρ\sin(2πr/(12n^2))$ in the phase formula. Independent spectroscopy or a calibration label could test that degeneracy. The full field also contains rate and shape information excluded from this decoder.

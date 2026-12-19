# Equal frequencies, different conversion rules

R376 showed that changing a multiplication loop can leave all linear frequencies unchanged. A single nonlinear return distinguishes these rules, but at weak amplitude the effect is small. Here two incoming modes are deliberately selected so their summed frequency can excite a third. The arithmetic affects whether this conversion is permitted at leading order. A second effect, a uniform displacement produced by the same waves, predicts a large part of the remaining phase error.

## Setup

Use the R376 one- and three-column east rule with counter increment f(x) on each north step. A string such as 01324 lists the five increments in order. Every permutation has the same linear spectrum. For the five-column Bloch cell, M denotes the primitive operator including its factor 1/8, and G the fifth-step term. Write μ for an eigenvalue of M and ω²=μ+G. The x amplitudes have squared norm one within a cell. The z and y phases are unit complex exponentials, with indices r and k modulo five. Each real wave is A times its exponential plus the conjugate.

Launch two lowest-branch waves with r=1, y indices k,l and opposite x momenta p and −p. The target has r=2, y index k+l and zero x momentum. Choose its highest branch. The algebra of addition modulo five permits the transfer. At p=0.1520828018 the two lower frequencies sum to the target frequency. N=165 columns with four cycles gives a small positive mismatch .00021966 in inverse model time. The finite run never assumes exact resonance.

## The selection rule

Write u,v for the input cell vectors and w for the output. Expanding the canonical equation to second order gives the sum-frequency coefficient

    C = (μ₁+μ₂+μ₃) 〈w, u v〉.

The product is sitewise. The terms come from q Mq and M(q²)/2. The target coordinate obeys a driven oscillator equation with forcing −A² C exp[iφ−i(ω₁+ω₂)t], φ=.37. At exact resonance the magnitude of the secular coefficient is |C|/(2ω₃). A frequency match alone cannot determine C.

For affine f(x)=c+sx the column reflection x→b−x with sb=−2c−k−l sends one input operator to the other. It reverses momentum and exchanges the cosines in the north energy. For simple input eigenvalues it swaps u and v up to phases. Their product is reflection even. At zero target momentum, the east matrix is the complete five-site Laplacian with equal off-diagonal weights. The north diagonal is largest on the two columns satisfying 2f+k+l=±2. Reflection exchanges these sites. Their antisymmetric difference is the unique highest mode, since the complete-graph term is scalar minus a rank-one positive term and the north diagonal attains its maximum only there. Thus the overlap vanishes. This argument is for the quadratic term, independent of the input amplitudes. It does not forbid other transfer processes.

Scanning 25 ordered phase pairs for each of the 24 permutations normalized to f(0)=0 gave no leading excitations for any affine rule. Every other permutation gave eight nonzero overlaps above 10⁻⁹. This count is numerical. The zero for affine rules follows analytically. A single suppressed channel does not identify an affine rule.

## Evolution and error controls

The real-space solver uses the full nonlinear force on every site. It projects onto w after propagation. The time step is staggered and the launch velocities include its free dispersion. A separate quadratic recurrence predicts each sampled complex coefficient including time-step effects. The analytical continuous-time solution is recorded as a control. The prescribed metric is the RMS complex error over times 80–160 divided by A² times 160. This is an amplitude test, not a measurement of total energy conversion or permanent particle loss.

At A=.0005 and step .05 the normalized output for 01324 was .008514 at l=1 and 5.37×10⁻⁹ at l=2. For 01243 the corresponding values were 7.25×10⁻⁹ and .007183. Both affine 01234 cases were below 1.2×10⁻¹⁵. Doubling the box with the same periodic pattern gave the same active result to the reported precision. Detuning the input reduced the first active signal to .001718. These are prepared extended waves, with mode-dependent readout.

The strongest active case missed the .0001 absolute prediction threshold at A=.0005 with .00010287 error, about 1.21% relative. At .001 this became .00041153, also missing the 2% relative target. At .00025 the error fell to .00002571. An independent fourth-order expansion reduced the .0005 error to 7.84×10⁻⁷. Suppressing just the second-order spatial mean in that expansion returned the error to .00010299. An unequal input ratio .5 on the affine graph left a small normalized signal 9.73×10⁻⁹ at .0005, consistent with higher-order conversion. The exact quadratic zero is not an all-orders prohibition.

## A simpler prediction using the mean

For distinct incoming modes the average of q Mq to leading order is 2A²(μ₁+μ₂)/5. All bare spatial operators have zero mean. With zero initial mean and velocity, this gives

    B(t) ≈ −A²(μ₁+μ₂)t²/5.

In the reduced equations, replace each primitive stiffness μ by (1+B)²μ and the forcing coefficient C by (1+B)C. These factors come from expanding F(q)=q+q²/2 around B. Propagate the two complex input oscillators and the driven target. No coefficient was fitted. This explanation was chosen after inspecting the initial tests. It reduced the original eight near-resonant trajectory errors by factors of 781–1293.

We then froze the prediction and ran 24 new cases with 205 columns, new momentum settings, amplitude .00075, two other permutations and four transverse phases. All nine active cases passed the required twentyfold reduction, with factors of 403–1591. The fifteen suppressed cases were retained but excluded from this improvement score as specified beforehand. The direct spatial mean differed from the prediction by less than .004% of its final predicted magnitude throughout the new runs. Symmetry relates some cases. These are checks of deterministic equations, not independent samples from a population of worlds.

The mean correction exploits extended waves with nonzero spatial density. At fixed total energy in an expanding volume the uniform term becomes small. It cannot by itself explain time dilation of a finite localized object, long-range gravitational bending or stability of matter.

## Reproduction

Run bash check.sh, bash series.sh, bash mean.sh and bash validation/check.sh from this directory. Use bash plot.sh to regenerate the illustration. All computation uses cloudml CPU. The primary arrays store time, measured target divided by A², discrete quadratic prediction and continuous-time prediction. The validation files also store the actual spatial mean. Results columns are f,l,N,mode number,A,step,frequency mismatch,absolute secular coefficient, measured and predicted normalized RMS, complex error, step sensitivity and normalized endpoint. In series.txt the last seven entries are measured and quadratic RMS, errors at second and fourth order and with the second-order mean suppressed, and sizes of the two fourth-order terms. In mean.txt the last three columns are baseline error, reduced-model error and improvement factor. The validation columns include mean error, active flag and pass flag. The initial mean analysis glob was narrowed to numerical filenames to exclude archive metadata.

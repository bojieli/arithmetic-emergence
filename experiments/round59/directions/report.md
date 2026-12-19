# Can a moving packet carry the product in different directions?

The prediction failed. At +48 after the second input, W passed all 25 pairs, X passed 21 and the diagonal passed 20. Those failures have different causes. X met every spatial criterion but the detector returned the opposite product sign in four cases. The diagonal decoded all 25 products, yet for a=0 the moving ball contained only 44.8–44.9% of projected intensity. The central plane alone gave 51.9–52.5% in those five cases.

## What was measured

The five-residue R52 graph increments the counter z by x on a forward Y step. At lab time 60 a moving neutral wave receives an added cosine in z′−by. Two steps later it receives one in ax′+j. Arguments use units of 2π/5. Both inputs have Gaussian envelopes of radius-ten support centered on the initial neutral centroid. The phase setting j runs from 0 to 4 in separate simulations. Both additions change only the current time slice. The velocity parameter is 0.35. All headings use the same 300 × 150 × 300 spatial grid, micro spacing and time step 0.2, periodic boundaries and 5 counter labels.

The neutral packet begins the intervention at different X positions. Before supplying either input we round the unperturbed X centroid to the nearest integer q in lattice units. It gives 0 on W, 99 on X and 72 on the diagonal. Using x′=x−q and z′=z−qy preserves the graph exactly. A forward Y step then changes z′ by x−q. Both inputs see their own operands only. No correction depending on the target product enters the measurement. The fractional centroid position still affects the envelope.

At each site we take the first cosine and sine counter components and their complex Fourier coefficients across j. Subtract the response of the second input alone. The first input alone and neutral background cancel under the phase average. The sum of squared magnitudes of these two complex components is the projected intensity. The y=0 plane uses only the cosine component. These measures differ in spatial extent and number of quadratures. Neither measures whole-field energy. The original detector sums the complex cosine coefficients over a y=0 moving disk of radius five to give D. It decodes the nearest fifth-root phase of D², divided by two modulo five, provided |D| exceeds 10⁻¹². The measured phase must give ab modulo five.

The moving radius-five ball must hold more than half the whole projected intensity, exceed the same local value on an identically driven blank and exceed twice the fixed and reflected controls. All centers use the independent unperturbed trajectory. Minimum pairwise separation was 12.06, above the diameter ten. The moving projected intensity beat the blank by more than 1,759 times in every carrier case. Blanks can still decode phases. For example, at +48 all W blanks succeeded. The measurement requires multiple phase settings, solo subtraction and an external reference path.

## Results

At +36 the joint scores for W, X and diagonal were 15, 5 and 6 of 25. For X, 15 met the phase criterion and 15 passed spatially, but just five passed both. At +48 the four X errors occurred for (a,b) equal to (1,4), (2,2), (3,2) and (4,4). At +51 only five X pairs decoded correctly while all 25 passed spatially. Over the nine prescribed times the phase scores were 217, 155 and 201 of 225 respectively. The spatial scores were 200, 195 and 170, and the joint scores were 192, 129 and 146. X and the diagonal never obtained all 25 joint passes at one sampled time. See [counts by time](counts.md). Repeated observations of the same inputs are dependent.

Among 144 nonzero products per heading, the frozen decoder gave the prescribed handedness 136, 90 and 126 times respectively, and the opposite handedness 0, 18 and 6 times. A single global phase correction cannot account for every error. A common offset could only align errors fitting a closed arc of width π/5 on a phase circle of circumference π. At the two primary times combined the maximum number in such an arc was 50 of 50 on W, 36 on X and 47 on the diagonal. This upper bound uses target labels only to diagnose failure. No offset was applied.

## Spatial cancellation and detector memory

A supplemental measure of cancellation is |D|² divided by the number of disk sites times their summed squared amplitudes. By Cauchy–Schwarz it lies between zero and one. A low value can also indicate very uneven magnitudes. At W +45 the median for erroneous inputs was 0.00000504 versus 0.00670 for correct inputs, despite substantially larger median in-disk intensity in the error group. At X +48 the respective medians were 0.00658 and 0.00598. Cancellation is an incomplete explanation across headings.

We also applied the fixed two-observation estimator from R59/filter. It uses D² plus the preceding D² three time units earlier and just D² for the first reading. It recovered 225, 159 and 211 of 225 phases on W, X and the diagonal. Joint counts became 200, 129 and 156. This receiver has memory. Pairing the current reading with all earlier readings at the preceding sampled time having different products gave the current answer in 2,116, 1,654 and 1,664 of 3,840 splices and the old answer in 1,564, 1,152 and 1,524. The splice changes receiver history only. It leaves physical rewriting untested.

## An extra reference can improve a weak blank

After inspecting X errors we fixed a supplemental reader using another simulation with the same a and b=0. It removes the phase of that reference from D before decoding. X and original small W were exploratory. Matched W and diagonal had yet to be inspected. Among the 180 observations with b nonzero, W stayed at 172 correct, X improved from 126 to 162 and diagonal from 162 to 180. Deliberately mismatching the reference by using a+1 gave 172, 86 and 138. But X blanks improved from 46 to 158 and diagonal blanks from 54 to 162 with the matched reference. This result shows how access to an input-dependent reference can help a phase measurement even when there is no carrier. The primary decoder remains unchanged.

## Checks and replication

The original 150 × 150 × 300 W rerun agreed with R59/volume on all 1,800 compared signals and fractions within 4.33 × 10⁻¹⁴. Increasing the X extent to 300 changed W carrier volume shares by at most 0.0000221 and plane shares by at most 0.0000218. Width sensitivity for X and diagonal and effects of other launch speeds remain open. The graph coordinate check covers both periodic seams in 20,000 translations per size.

For saved data run the following in this directory with the R59/volume archive present.

```sh
python3 run.py
python3 bounds.py
python3 coherence.py
python3 filter.py
python3 pilot.py
python3 summarize.py
```

To rebuild the simulations on an authorized CUDA host, generate.py derives directions.cu from ../volume/volume.cu. Run sh launch.sh 0 150 and then sh launch.sh AXIS 300 for AXIS 1, 2 and 0. The script uses SSH alias cloudml and GPU 0. The three protocols and matching SHA-256 files describe the timing of the primary, phase-spread and paired-reference decisions. The coherence and two-observation checks are supplemental.

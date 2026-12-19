# Can a nearby detector read a sum without one global phase reference?

A detector can form its phase reference from each pair of receiver values. This cancels an arbitrary common phase offset at that pair. It still requires access to a substantial part of the spatial cycle and coherent measurement within each pair. A common phase offset is a restricted model of synchronization error. Taking samples at different physical times can also change relative amplitudes and phases.

## Field and measurement

Use the round 28 square. Each of its four vertices carries a 23-site spatial cycle d and a 48-site internal cycle j. The complex field follows

$$\ddot u=(0.5G+0.25D_{23}+16D_{48})u-(1.3-0.1\log|u|^2)u,$$

where G sums neighbor differences on the square and each D is a cyclic second difference. With $E_{s,r}=\exp[2πi(sd/23+rj/48)]$, opposite left vertices start at $1±0.45(xE_{1,a}+yE_{4,b})$ and opposite right vertices at $1±0.45zE_{2,c}$. The three phases x, y, z are independent uniform unit complex numbers. Set $\dot u=i\sqrt{1.3}u$. Read the two right vertices U and V at time 16 after 256 centered steps from a second-order start.

The ordinary signal H is the half-difference $(U-V)/2$. Its spatial tag 7 carries the sum $a+b+c$ at cubic order. Use D consecutive spatial sites and J internal sites. For each j form $y_j=\sum_d w_d H_{dj}$ over the sampled sites, then choose the largest of all 48 scores

$$\left|\sum_{j\in J} y_j e^{-2πirj/48}\right|.$$

Only the final accuracy check uses the true sum. Convert the winning residue to the signed interval from −24 to 23. All test triples have true sums between −23 and 23. A detector always outputs a label here. There is no confidence threshold.

Spatial truncation leaves large unwanted waves. For $B_k=\sum_d w_d e^{2πikd/23}$ impose $B_7=1$ and minimize

$$\sum_{k\ne7} P_k |B_k|^2 + 10^{-9}\sum_d |w_d|^2.$$

The assumed powers are 1 for the first-order tags ±2, $10^{-4}$ for other possible cubic tags and $10^{-8}$ otherwise. These are design weights. Cubic tags have the form $i+4j+2k$ with $|i|+|j|+|k|≤3$, $i+j$ even and k odd by the square reflections. The 20-site weights suppress unit first-order amplitude below $4.7×10^{-8}$ and unwanted cubic amplitudes below 0.00048. Other tags can still leak.

## Blind test of the original receiver

A 96-triple pilot used operands from −3 to 3. Before generating the larger-label data we fixed the receiver weights and window comparisons. The first holdout used 128 triples with all three absolute operand values from 4 through 7. The second used 64 triples with magnitudes from 8 through 23. Each triple got one launch. These are disjoint finite samples with one phase draw apiece.

* Full 23 by 48 sampling recovered 128 of 128 and 57 of 64. With all 23 spatial sites and only four adjacent internal sites it recovered 125 and 46. With 20 by 8 adjacent samples it recovered 103 and 40. Flat truncated Fourier weights at 20 by 8 gave only 18 and 3.
* A single spatial site and eight consecutive internal samples gave 18 and 3. In the first holdout 12 spatial sites by eight internal sites gave 37. A small number of samples works better along the internal direction than along the spatial direction.
* On the first holdout eight internal samples at stride six with all spatial sites gave 41 correct. At these locations the Fourier templates for r and $r+8$ coincide. A near-tie rule chooses the lowest residue within relative tolerance $10^{-10}$. Adding site 1 broke this exact alias and gave 128 correct.
* Independent Gaussian reading phase errors of 0.001 radians RMS reduced the 23 by 8 result from 127 to 11 on the first holdout. A single random phase shared within each spatial row but independent across rows gave 50. Adding the phase error only after spatial filtering gave 127. The order of measurement matters.

## Pairwise phase cancellation

After seeing the above results we changed the local measurement to

$$H' = \frac{U-V}{2}\frac{\overline{U+V}}{\max(|U+V|,10^{-90})}.$$

Multiplying both receiver values at any site by the same unit complex number leaves this quantity invariant. Independent uniform phase rotations applied separately to each pair gave identical decisions. The detector mixes the odd and even parts of the field. The reference includes signal-dependent modulation that can alter the spectrum. This nonlinear measurement is an extra operation.

At 20 by 8, pairwise cancellation yielded 128 of 128 and 58 of 64 on the previously seen larger-label sets. With independent receiver phase errors of 0.001 radians those counts fell to 124 and 32. For a separate path diagnostic on the first 32 cases of the first holdout, remove spatial tags ±5 from the acceleration throughout propagation. Full-aperture target amplitudes dropped more than tenfold in all 32 for both detectors. The median blocked-to-live ratio with the local reference was 0.00524. This supports the role of the intermediate in that subset. It does not prove that the detector never contributes to the sum.

## Fresh evaluation after the detector change

Freeze both detectors and draw 128 new ordered triples with operand magnitudes from 4 through 12, excluding the earlier triples. At 20 by 8, the original receiver got 85 correct and the paired receiver got **126 of 128** with an independent arbitrary common rotation per pair. This uses 320 complex site readings out of 2,208. A narrower 12 by 8 receiver got 110 with pairing, up from 43. The 20 by 4 paired receiver got 122. Full paired sampling gave 128, up from 115.

With independent receiver errors of 0.0001, 0.001 and 0.01 radians, the 20 by 8 paired counts were 126, 110 and 20. Full paired sampling gave 128, 128 and 105. Noise trials here use a single fixed sequence per setting. A wider measurement can compensate for some of the loss of relative phase precision. These checks concern phase errors applied to a common time slice. They leave genuinely asynchronous sampling, physical implementation of the local comparison and autonomous decoding open.

Run `python3 run.py` with a C++17 compiler to rebuild the embedded solver. The script simulates the full field and masks the readout. The results record sampled triples, fixed windows, choices of phase error and correct counts. Two runs reproduced the same output.

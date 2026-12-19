# A product can be read after the pulse is already moving

The second operand was supplied after the first had propagated for one tick. Three ticks after the first injection, an absolute-response detector recovered all 25 products modulo five for each of three directions of carrier motion. **The same reader failed the two-time persistence test in all three directions.** The arithmetic operation can occur in a moving field, but the measurements do not establish that the resulting label stays with the carrier.

## Experimental sequence

Use the real logarithmic wave model from ../../round52/mobile/report.md. A base site has integer coordinates x,y,w and five residues. A positive Y step increments y and adds x to the residue. X and W leave the residue fixed. Short bonds of weight 0.25 connect nearest sites. Long bonds of weight one connect sites five steps apart and keep the same residue. The microscopic spacing and time step are both 0.2. Launch the 0.35 Gaussian carrier with internal amplitude +0.004 on the 300 × 120 × 300 grid. Advance 300 ticks to time 60, with no operands present.

Choose the nearest micro-site to the tracked center of the unperturbed field. For W, X and diagonal motion the chosen (x,w) origins are (0,99), (99,0) and (72,72), with y=0. Write the origin as (o,0,w₀).

1. At relative tick zero add one to the field at (o+a,0,w₀) with residue s. The previous slice stays fixed. Advance one tick.
2. Add one at each site of a five-site line at y=b and w=w₀+3−|b| with x from o−2 through o+2 and common residue k. This includes b=0. This input never uses a. The first update never uses b.
3. Measure the sum of field values in the detector ball and form the connected response from four runs, C = joint − A only − B only + unperturbed field. Repeat for all k=0,…,4. The detector receives five responses.
4. Choose the k with largest |C| and abstain if the top two differ in magnitude by at most 10⁻¹². Subtract the winning k in a matched a=0 experiment, reducing modulo five. The operands a,b range independently from −2 through 2.

The apparatus supplies the spatial inputs, impulses, five probe settings, reference subtraction, timing, trajectory and detector calibration. The experiment uses 156 full continuations per direction, reusing single-input and unperturbed controls. These deterministic cases do not measure a general-purpose multiplication rate.

## Why the first interaction selects a product

The closest sites on the two supports differ in y and w by a total of three short steps. A five-site move cannot reduce the required number of steps. At b=0 the w distance of three can also be covered by +5,−1,−1. Every shortest path stays in column o+a. At tick two the first pulse has propagated twice, and the second once. For the two arrivals at a common ordinate y to have the same residue requires

    s + (o+a)y ≡ k + (o+a)(y−b)  (mod 5).

Thus k ≡ s + (o+a)b. Subtracting the matched a=0 index removes s+ob. Earlier updates have no common nonlinear site. At tick three only the local nonlinear interaction contributes to the connected response. All possible meeting sites lie within the first detector ball, making its sum equal to the global sum at this time.

At a meeting site with unperturbed value c and signed arrivals u,v the response is

    F(c+u+v) − F(c+u) − F(c+v) + F(c),
    F(z) = 0.004 z log(max(z²,10⁻¹⁰⁰)).

The background changes the sign and size of this difference. On these three checkpoints all correct responses to two positive inputs were negative. A detector choosing the largest signed value instead of the largest magnitude abstained in all 25 high-precision cases per direction. A blank background gave positive response. This sign effect is why the two readers must be distinguished.

## Independent local and full simulations

A GPU saved four cubes of side 35 around each checkpoint. A 45-digit Decimal CPU stencil replayed the local field from the first two slices and advanced sparse perturbations on every reached site. It used the same symmetric bonds and source amplitudes. Only sites in the overlap at tick two can contribute nonlinear terms. For those sites the two-tick background cone is contained in the saved cube. Background continuation outside the crop is irrelevant because all terms requiring it cancel between single-input and joint trials before first interaction.

An independent first-arrival calculation enumerated the two-step and one-step paths using the actual edges, without using the product formula to choose a residue. Its responses and the CPU stencil agreed within 1.3 × 10⁻⁴⁵. The CPU starts from stored double-precision checkpoint values. Its extra digits test the subsequent calculation. The full GPU aperture sums for s=0 agreed with the stencil within 8 × 10⁻¹³ against a smallest correct magnitude of 2.41 × 10⁻⁸.

The local calculation recovered all products at each starting residue. Reversing either sign or both gave the same winning indices for the absolute reader. Removing either input, removing the local nonlinearity or removing short hops caused complete abstention. Disabling the twist at injection left only the nine zero products correct and none of the 16 nonzero products. Empty space in the same graph also supported the calculation, so the carrier is unnecessary for the local operation.

## Does the result stay readable?

The moving detector tracks the independent background center with physical radius five. The table gives correct counts out of 25 with the original absolute reader.

| Time after A | W | X | Diagonal |
|---:|---:|---:|---:|
| .6 | 25 | 25 | 25 |
| 1 | 25 | 25 | 25 |
| 5 | 23 | 18 | 19 |
| 10 | 23 | 22 | 10 |
| 20 | 21 | 10 | 6 |
| 24 | 25 | 13 | 9 |

The W result returned to 25 at time 24 after earlier errors. None passed both required late measurements. An exploratory signed reader got 25 at both late times on W but had failed at first contact. Swapping readers after seeing results would change the criterion.

**Implementation discrepancy.** The original fixed detector in passage.cu remained at the tick-three background center. Its offset from the planned injection origin is 0.293 physical units for W and X and 0.124 for the diagonal. The moving results are unaffected. The follow-up in ../aperture/report.md measures the true origin, the earlier fixed detector, a reverse-direction control and smaller disjoint apertures. It computes the full pointwise connected field before summing.

## Reproduction

The frozen prospective record is protocol.md. The files checkpoint0.bin through checkpoint2.bin contain raw little-endian doubles indexed by tick −1,0,1,2 then w,y,x,r. The three spatial indices run from −17 through 17 relative to the injection origin. In history files each row gives direction index, a,b,k and six pairs of aperture sums for moving and original fixed detectors. Operand value 9 denotes an omitted input. The corresponding .args files record direction, injection indices, checkpoint flag and the six moving detector positions in grid coordinates.

    shasum -a 256 -c protocol.sha256
    python3 local.py
    python3 run.py
    python3 verify.py

The scripts use the Python standard library and the stored round 52 positions. To regenerate the GPU data first run python3 launch.py with the authorized cloudml alias, GPU 0 and CUDA 13.1.

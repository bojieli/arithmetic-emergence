# A phase receiver that works across the three tested headings

Squaring each complex detector pixel before adding the results recovered all 675 sampled products. The original detector added the pixels first and recovered 573. The pointwise receiver needed no flight direction, prior observations or operand labels. It still required a known moving center, subtraction of the second-input-only response, and five separate phase settings for each pair. These are 25 input pairs observed at nine times for each of W, X and diagonal motion. They give 675 correlated observations, including 432 nonzero products.

**Decoding and spatial retention remained separate.** Only 565 of the 675 pointwise readings passed the original volume tests as well. W, X and diagonal scores were 200, 195 and 170 of 225. On the identically driven blank, the same pointwise reader recovered 345 of 675, including 195 of 225 along W. A readable phase can survive in a weak signal.

## Operation

At each position in the radius-five moving disk in y=0 we record the complex coefficient Dᵢ of the first scanned phase harmonic of the cosine component of the five-label residue. The R59/directions protocol describes how the first operand b and second operand a are written, with j from 0 to 4 indexing the second phase. Form the sum Q = ΣDᵢ², round its phase to the nearest of the five equally spaced angles, and divide that index by two modulo five. The doubled phase removes a sign ambiguity. Samples with |Q| ≤ 10⁻²⁴ are rejected.

Suppose each pixel carries the target phase 2πab/5 times an arbitrary real amplitude. Positive and negative amplitudes may cancel in the original sum. Squaring each pixel first preserves the target doubled phase while all squared amplitudes add. The measurement is invariant under any real orthogonal transformation of the pixels, including permutations. This property removes the need to select an orientation after locating the disk. A change of the physical propagation direction can still change the pixel phases.

## Alternatives frozen before running

For each of four strip orientations we also summed inside individual strips before squaring and adding across strips. Fixed X and X+W bins each recovered all cases. Fixed W bins recovered 625, and X−W bins recovered 655. Binning by the coordinate along the known heading gave 675. Its perpendicular counterpart gave 605. Radial annuli and an equal combination of four normalized strip estimates each gave 675. Multiple successful choices make the pointwise result less dependent on bin design. The proposed test to rule out nonnegative strip mixtures found no common violation of a sector boundary. All instruments and blank counts appear in [counts](counts.md).

## Measurement sensitivity

The [derivation](derivation.md) proves a necessary and sufficient angle condition on an observed complex field and derives the smallest relative Euclidean perturbation of the disk vector that could reach a decision boundary. We constructed a perturbation on each closest boundary, checked its length and crossed it in both directions. The smallest guaranteed radii, rounded down after accounting for the rejection cutoff, were 22.52% along W, 12.45% along X and 16.56% along the diagonal. The largest observed undoubled phase error was 9.764° against a decision limit of 18°. These bounds concern the measured complex coefficients. They leave perturbations during propagation and the effects of center errors open.

In a secondary analysis after seeing X and diagonal outcomes, the inner radius-2.5 disk and its complementary annulus each recovered all 675 answers independently. The inner disk held a median 38.8–42.2% of in-disk cosine intensity, depending on heading. Selecting one site per five-by-five cell recovered 509, and the single nearest site recovered 425. Both broader subregions contain useful phase information. The experiment does not isolate one physical site as the memory.

## Reproduction

The small prevalidation replicated the W (1,1) case including blank, matching R60/instant strip sums within 5.77 × 10⁻¹⁵ and all carrier phases. Matched 300 × 150 × 300 runs reconstructed all R59 disk sums and intensities within 1.16 × 10⁻¹⁴. The original settings and observation times stayed fixed. These new measurements reuse known trajectories.

Run the following commands with Python 3 from this directory and the R59/directions and R60/instant archives present.

```sh
python3 run.py
python3 summarize.py
python3 certificate.py
python3 distance.py
python3 bound.py
python3 aperture.py
```

Each binary file alternates an ASCII metadata line in the R59/directions format with 2,601 little-endian pairs of double precision values on a 51 × 51 square around the nearest center site, X varying fastest. Positions outside the disk are zero. generate.py derives disk.cu from R59/directions. For a fresh run on the authorized CUDA host, use sh launch.sh 0 150, then sh launch.sh AXIS 300 for AXIS 1, 2 and 0. The runner uses cloudml GPU 0. The saved protocol digests separate the primary readers from the supplementary tests.

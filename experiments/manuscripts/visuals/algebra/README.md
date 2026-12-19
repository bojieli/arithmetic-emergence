# Arithmetic visualizations

All diagrams are generated locally from equations and simulated fields. Each PNG is the final frame before GIF palette reduction. The animations show the following.

- Order (`order.gif`) and poster (`order.png`). X followed by Y reaches (1,1,1). Reversing the two steps gives (1,1,0).
- Product (`product.gif`) and poster (`product.png`). After three X steps, each Y adds 3 to z. The result is (3,2,1) modulo five.
- Inference (`inference.gif`) and poster (`inference.png`). A simulated tap on 125 sites yields 18 distinct first-band responses on the Heisenberg graph and 39 on an isospectral carry convolution. Each stack counts equal values, ordered horizontally by rank among distinct values. Spacing between stacks does not encode numerical distance. Both endpoints are labeled to three decimals.

## Construction and checks

[render.py](render.py) implements the right products X taking (x,y,z) to (x+1,y,z) and Y taking it to (x,y+1,z+x) modulo five from the [group definition](../../01-arithmetic.md). Intermediate points on arrows illustrate motion between discrete states. The displayed coordinates update on step completion.

[data.py](data.py) constructs the actual graph Laplacian divided by eight and the exponent-25 central carry conjugation from [R614](../../../round614/uniqueness/report.md). It computes the exact linearized evolution in floating point for a unit initial velocity at the origin and zero initial displacement, then fits the [R628](../../../round628/response/report.md) ramp and sine coefficients from t=0,2,…,160. Each detector value (`detectors.csv`) is the first sine coefficient divided by the ramp coefficient and the band rank ten. Both rows agree to within 10⁻¹⁰ with direct spectral projectors and with the frozen R1083 library (`../../../round1083/robust/bank125.npy`). Stacks group values rounded to nine decimal places. The initial five rows of 25 dots are detector indices. The animation shows sorting, with no time evolution implied by the dot paths. The simulation uses ideal linear data, without the nonlinear or digitization errors of the six-pulse protocol. Distinct counts distinguish these examples only. [R616](../../../round616/audit/report.md) uses full histograms to identify a regular group.

Run these commands locally from this folder with NumPy, Pillow, and Arial Regular and Bold available. Set FONTS to the directory containing Arial.ttf and Arial Bold.ttf if outside the macOS default.

```sh
for script in data render verify; do
  uv run --offline --with pillow --with numpy python "$script.py"
done
```

Verification (`check.txt`) decodes all frames, checks durations, looping, sizes and final-frame consistency. Checksums (`hashes.sha256`) describe the delivered files. Font, numerical library and encoder versions can affect exact bytes.

## Recovering five lost readings (`loss.png`)

**Caption** — In this exact 15-state teaching example, inverse operations contribute equal values. An odd count recovers a 3. The missing sum and sum of squares recover two copies each of −2 and 1. The detector positions remain unknown.

**Alt text** — After setting aside the known source reading 6, the surviving list contains six copies of −2, two of 1 and one of 3. Add the missing 3 and return the source to the calculation. The sum of the known readings is 2 against a target of zero, and their squares sum to 80 against a target of 90. Halving the deficits gives x+y=−1 and x²+y²=5. The missing pairs are −2, −2 and 1, 1.

This is a schematic with an actual projector, independent of the 125- and 625-site simulations. On the additive group ℤ₃ × ℤ₅ take the orthogonal projector P onto nonconstant functions of either coordinate separately, a six-dimensional direct sum. In the source row at the origin, 15P has entries 3[a=0]+5[b=0]−2 for coordinates (a,b), where each bracket equals one if true and zero otherwise. The scale factor 15 gives integers and a source reading of 6. Symmetry pairs (a,b) with (−a,−b). The full row sums to zero, and the sum of squares is 15 times the rank, or 90. Dividing each displayed reading by 6 would give the source-normalized convention of the [identification manuscript](../../01-arithmetic.md) and a squared sum of 15/6. The equations imply xy=−2, so the missing values are the roots of z²+z−2. Exact readings and a known source are assumed. This example makes no finite-noise guarantee.

Run `uv run --offline --with pillow python loss.py` in this folder. The [script](loss.py) checks the projector row and recovered multiplicities with integers and renders the figure using the [shared drawing functions](../overview/draw.py).

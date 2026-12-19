# Halving the initial amplitude

Figure (`scaling.png`) · Computed ratios (`ratios.csv`) · Verification (`check.txt`)

**Suggested caption** — When the initial wave amplitude halves, how much less does the internal rotation charge change? With only the lowest positive mode excited, the reduction grows from about eightfold to 513-fold as the cycle grows. Adding the highest mode at equal amplitude gives about a twofold reduction for every cycle tested.

**Alt text** — A logarithmic plot compares cycles of 5, 7, 9 and 11 states. For a single initial mode the reduction factors are 8.005, 31.970, 127.945 and 512.969. With the lowest and highest modes together the factors are all very close to two. The vertical scale increases fourfold per grid interval.

## Interpretation

The charge tracks internal rotation. The comparison uses the largest absolute change in that charge during the first 100 time units divided by the magnitude of its own initial value. If that fractional change scaled as the third power of amplitude, halving the amplitude would divide it by eight. The single-mode results are close to factors of 2 raised to the powers 3, 5, 7 and 9. The mixed-mode results are near the first power. The arithmetic explanation in the [protocol](../../../round1160/cycles/protocol.md) depends on which modes have to be generated before a combination of labels can wrap around the cycle.

This comparison addresses the response to changing amplitude. It does not measure a lifetime, prove exact charge conservation or compare the absolute charge changes of different launches. The lines connect the four tested odd sizes only.

## Source and checks

[draw_scaling.py](draw_scaling.py) reads the R1160 simulation output (`../../../round1160/cycles/data.log`) directly. It selects nearest-neighbor links (second column 0), both preparations (third column 0 or 1), amplitude divisors d=16 and 32 and time step 0.05. The vertical coordinate is peak(d=16) / peak(d=32) using column six. Both initial amplitude and initial velocity of every excited mode halve in this comparison. The mode labels are 1 alone or 1 together with (N−1)/2. The lowest positive linear frequency is fixed across cycle sizes. Ring size counts internal states, each carrying a real value.

The [solver](../../../round1160/cycles/cycle.cpp) integrates torque to resolve very small changes that direct subtraction of two nearly equal charges cannot resolve. The plotted decimals identify the ratios at the specified step. They do not express continuum precision. At a different time step the small differences among the mixed-mode ratios can change sign. See the step-size checks (`../../../round1160/cycles/score.log`).

The script checks the 16 rows, verifies all eight ratios against the archived scorer, decodes the PNG and checks all marker positions and colors. The 1024 × 1080 image was visually inspected at 400 pixels wide. Run the command here with Python 3, Pillow, and Georgia, Arial and Arial Bold in the macOS supplemental font folder or a folder named by the FONTS environment variable. The script uses the [shared figure primitives](../overview/draw.py).

```sh
uv run --offline --with pillow python draw_scaling.py > check.txt
```

## Five oscillations, five equal readings (`sampling.png`)

**Suggested caption** — A wave makes five oscillations around a ring of five sites. Each site samples the same phase, so its reading agrees with a constant. Changing the phase changes the shared value.

**Alt text** — The upper cosine curve passes through all five points at 0.5, the value of a horizontal dashed line. Shifting the phase from 60 to 120 degrees moves all five readings to −0.5. Both curves complete five oscillations over the full ring.

This is a mathematical illustration of the cyclic sampling rule used in [R1160](../../../round1160/cycles/protocol.md). Draw one unwrapped ring with site coordinate u from −½ to 4½, identifying its two ends. The five integer sites j=0,…,4 satisfy cos(2πj+φ)=cos(φ). A five-oscillation wave has the same samples as the constant cos(φ) for every phase φ. The continuous curve is an illustrative extension between the sampled values. This identity by itself does not determine the strength of interactions.

[Source script](sampling.py) · Numerical checks (`sampling-check.txt`). The script uses the shared drawing functions and fonts listed above. It verifies both analytical levels at all five sites and checks the rendered marker centers. The figure was inspected at a width of 415 pixels.

```sh
uv run --offline --with pillow python sampling.py > sampling-check.txt
```

# Visuals for the clock manuscript

Three numerical illustrations, all 1080 × 780, at 15 frames per second. The PNGs are full-color posters of the final states before GIF quantization. The animations replay deterministic model runs. The diagrams, time compression and explanatory labels are editorial choices.

## Data and interpretation

The historical ordering figure below uses the archive labels. The current article relabels the same three frames C, A, B as A, B, C respectively, so the middle frame in Section 5 is B.

* [Ordering](order-time.gif) · [Poster](order-time.png). [R535](../../../round535/order/report.md), unit gradient, clean long-gap wave at cell 0, zero-based trial 3. This is a specific illustration from the long-gap control, separate from the 480 short-gap tests. The script regenerates the run and identifies the first clean long-gap trial in the panel with input permutation [1,2,0]. A, B and C have withheld simulation times 2.3125, 3.1875 and 1.3125. The curves show the same single residue component X−1 across periodic axial cells −5 through 12. Dashed lines repeat the other traces. The solver uses all 625 local components and the force stencil at neighboring cells. Only A passes positivity and rank tests. Along C→A→B the two fitted durations are .99724 and .87341 in the supplied force units. Reversal is ambiguous.
* [Dilation](dilation.gif) · [Poster](dilation.png). [R740](../../../round740/covariant/report.md), mode 2, files r.04_2_rest.dat and r.04_2_boost.dat. The imposed boost uses v=.5337 and c=.71276819. The two independent numerical evolutions provide the complex field at the rest center and along the supplied moving ray. Dials show unwrapped phase modulo a full turn, graphs its cosine, and counters total phase divided by 2π. The ratio over equal lab time is affected by chirp. The matched-age rate ratio .66282908 compares moving phase across frames 16–64 with resting phase at times shortened by the analytical factor .66282902 and normalizes each by its own interval. It tests a covariantly prepared solution in a uniform model.
* [Return](return.gif) · [Poster](return.png). [R1073](../../../round1073/direct/report.md), mixed profile, width 120 and strength .008. The upper graph comes from m960 row 1 of paths.npz, divided by the wave speed. This trailing trend was precomputed from the original numerical run and used as a query path for direct sampling. The lower graph is the directly sampled phase age with .046 amplitude correction (column 3) minus the [R1072](../../../round1072/tracker/jitter.py) path benchmark using the offline trend and a 45-frame velocity estimate. The second-half test is a separate [path-independent inequality](../../../round1081/limit/report.md). Mean gain across endpoints 880–960 is 10876.523 μtime, gain at 450 is 5337.269, and the allowed increment is 5473.273. Their difference is +65.982 μtime. The bound assumes the free incident plane. The instantaneous error at the final frame measures something different.

## Replay

Use the project R408 Python environment with NumPy and SciPy, librsvg's rsvg-convert, FFmpeg and ffprobe. Fonts are Georgia and Avenir Next, with Arial Unicode MS for symbols. Run from this folder.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
../../../round408/clocks/.venv/bin/python -B extract.py
../../../round408/clocks/.venv/bin/python -B draw.py
sh inspect_frames.sh
```

The extraction writes data.json and checks the recovered middle, matched-age rate and second-half excess. The renderer reads only this JSON and can run independently. The inspection script decodes four frames from each GIF into temporary check sheets. The archived SHA-256 values identify the delivered versions. Different renderers and fonts can alter the output bytes.

## Additional quantitative posters

[Tracking comparison](comparison.png) reports the W, M and P numerical return histories from [R1073](../../../round1073/direct/report.md). Both readouts use .046 and the same offline path benchmark. The original instantaneous centroid and the endpoint of a trailing 33-frame fit select different query positions for the same physics. Divide RMS error at times 180 through 960 by the maximum absolute predicted age shift in that interval. The right column gives this denominator in millionths of a simulation time unit. Lower average error does not ensure every interval passes.

[Second-half forecast](forecast.png) uses the original instantaneous R36 center and the four held-out M ramp widths, with d = 100 now available in [R1079](../../../round1079/scan/main.csv). [R1080](../../../round1080/forecast/predictions.log) forecasts and numerical measurements use the second-half excess of projected gain plus .046 times the amplitude integral. Subtract the reading at 450 and the incident-plane half budget from the mean gain at 880 through 960. RMS error is the square root of the mean of four squared forecast-minus-measurement differences. It measures deterministic discrepancies, without a statistical uncertainty model. This four-case comparison differs from the earlier seven-case panel across all three profiles.

Run `../../../round408/clocks/.venv/bin/python -B posters.py` here. The script recomputes both posters from local records and writes the unrounded values in [posters.json](posters.json).

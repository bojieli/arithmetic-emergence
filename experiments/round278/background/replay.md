# Reproduction

From this directory use Python 3. Figure generation also uses rsvg-convert.

~~~sh
set -e
for m in protocol forecast data;do shasum -a 256 -c "$m.sha256";done
python3 run.py --predict
python3 run.py
python3 figure.py
~~~

The measured forecasts are in forecast.txt, the independent cubic Fourier checks in fourier.txt and the direct observations in raw.txt. The first command to run.py scores and expands the Taylor coefficients for each planned amplitude. The second reads these predictions and analyzes six finite-amplitude launches per condition. The grouped input table is schedule.json. The original anchors are included in anchor.txt. The optional anchors.py depends on the sibling R266 folder.

For fresh authorized CUDA acquisition use a copy without the three measurement text files named above. Run python3 prepare.py to regenerate the input lists. The included params.h, jet.cu and direct.cu are sufficient together with dual.cuh. The optional generator generate.py constructs those files from the original source. Run python3 acquire.py vacuum, then python3 acquire.py jet. The first command builds a single independent C++ Fourier prediction process and the second uses GPU 1 on cloudml. Run python3 run.py --predict and save a fresh local prediction integrity file with the following command before direct trajectories.

~~~sh
shasum -a 256 run.py forecast.txt fourier.txt predictions.json > forecast.sha256
python3 acquire.py direct
python3 run.py
~~~

The direct launcher checks that forecast manifest before using GPU 1. All acquisition uses temporary remote builds. Stored hashes do not provide independent timestamping. The run matrix and solver sources were fixed before forecasts. The scoreboard and forecasts were fixed before direct held-out launches. Raw direct rows give index, the signs on A and B, period, free quadratic, centered interaction addition, further correction and uniform contribution already counted in the free term. The Taylor rows give representative index, period, the three mixed coefficients, free energy of the isolated background and isolated center value. A repeated amplitude reuses the Taylor trajectory from the corresponding representative row. The vacuum rows contain index, period and the three signed cubic response predictions at representative amplitude. The doubled signs of backgrounds refer to opposite displacements or polarities as named in schedule.json.

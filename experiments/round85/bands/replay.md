# Reproducibility

Use Python 3.11 or newer from this directory. The archived data require no GPU or network. The main scoring uses only the Python standard library. The supplemental audit compiles a C++17 checker in a temporary directory. Figure export needs rsvg-convert. The original interpreter was Python 3.15 on macOS.

```sh
shasum -a 256 -c protocol.sha256
shasum -a 256 -c curvature.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 curvature.py
python3 audit.py
python3 rays.py
python3 bounds.py
python3 figure.py
```

The first hash file records the primary design, forecast and simulation inputs before acquisition. The second records a supplemental prediction before the 0.58 and 0.73 speed series, after the initial 0.68 pairs. These hashes are local records without third-party time attestation. The primary formulas in forecast.py were fixed before any R85 response was observed. The aggregation, independent audit, figures and discussion were developed during and after acquisition. The second design does not alter primary scoring.

## Files and identifiers

The 44 settings appear in settings.py in acquisition order. For setting number $i$, run identifiers have the form $10i+j$. Suffixes 0 through 4 are successive trials of the vacuum speed match. The last such trial is the reference. Suffixes 5 and 6 are the +10 and −10 source trials. For the first four settings, suffixes 7, 8 and 9 are nonlinear controls at 0, +10 and −10 with the same calibrated launch. The first 36 settings are primary, the next four move the source outward and the last four increase box length and ramp. The single calibration setting is number zero.

The 41 rows of each raw file contain 111 numbers each. The first three are the trial identifier, tick and nominal longitudinal site. For tangent trials the next four are real and imaginary projection coefficients followed by two vacuum gradient averages (standard and cosine weighted). The gradient columns are set to zero on driven runs and do not enter any field prediction for those runs. The next four are total action followed by its X, Y and W centers. The remaining 25 quadruples cover longitudinal positions from 12 sites before the nominal center to 12 sites after. They contain real and imaginary local coefficients and two zero placeholders. Nonlinear controls place total counter energy and its three centers in columns 4–7. The placeholders in their final quadruples contain the source-only eight-step average field and transverse gradient. See methods.md for definitions.

The main results retain successful and preceding vacuum matches, predictions, trajectories, matched comparisons and nonlinear controls. The field named T is the standard template. Tc uses the cosine variant. The metrics under primary exclude the calibration run, with absolute relative errors expressed as fractions. The supplemental rays.py uses only decimal arithmetic to compare two local group-velocity roots independently of the finite-packet data. It writes rays.json. The script bounds.py writes the descriptive calibration sensitivity analysis to bounds.json. The file curvature.json records analytic checks and the supplemental subset. The independent audit uses grid.cpp to sum the separable launch profiles and differentiate the approximate squared periodic field by finite differences in squared radius. It checks both template averages at launch and the total action. To match the sampled periodic approximation, grid.cpp uses the same negative displacement at an exact transverse half-period tie. The initial checker used the opposite tie convention, shifting the widest launch estimates by about one part in ten million. After correcting the checker, the largest relative discrepancy was below 2.36 parts in ten billion. This affects no acquired data or forecasts. It also recomputes the bend by a separate fit on each trace before differencing.

## Fresh acquisition

Copy the supplied source, scripts, prior.json, protocol files and hash records to an empty directory without any raw files. The driver skips existing raw files. Use a host you are authorized to access. The original sends CUDA source and arguments by SSH to the cloudml alias, uses CUDA_VISIBLE_DEVICES=1, and compiles with nvcc -O3 -std=c++17 -arch=native in a unique temporary directory. The device was an NVIDIA M403. The driver made 204 sequential calls totaling 1,168 seconds, including build and connection overhead. Changes for another environment require a documented driver change and updated local hash record. Low bits can vary across platforms.

```sh
python3 instrument.py
python3 settings.py > acquisition.log 2> device.log
python3 run.py
python3 curvature.py
python3 audit.py
python3 rays.py
python3 bounds.py
python3 figure.py
```

The first command regenerates the supplied instrumented bands.cu from the R81 tangent.cu. The full nonlinear solver is R81's force.cu. The inherited supporting files cases.py, base.py, design.py and polar.py expose earlier experiment functions used by settings.py and forecast.py. Use only the entry points listed here. Running inherited scripts independently can generate unrelated files.

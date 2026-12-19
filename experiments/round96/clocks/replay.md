# Reproducing the simultaneous clock experiment

Run from this directory with Python 3.11 or newer. Archived numerical analysis uses only the Python standard library. SVG export to PNG uses rsvg-convert. The original interpreter was Python 3.15 on macOS.

```sh
shasum -a 256 -c protocol.sha256
shasum -a 256 -c perturbation.sha256
shasum -a 256 -c derivative.sha256
shasum -a 256 -c site.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 audit.py
python3 compare.py
python3 coefficients.py
python3 site.py
python3 figure.py
```

The primary design, trial generator, solver and forecast functions were hashed before data acquisition. The derivative design followed the first two pairs at speed 0.49 and before any speed-0.56 trials. The single-site experiment was specified separately after early distributed readings. Hashes are local provenance records without third-party time attestation. The aggregation, independent checks and graphics were developed during or after the runs.

## Files

The main settings are listed in settings.py. For configuration $i$ the trial ID is $10i+j$ where $j=0,\ldots,4$ are successive vacuum matches. The last attempted vacuum is the reference. Suffixes 5 and 6 identify the positive and negative drives. Configurations 0 through 15 are primary, with number 0 providing a single first-harmonic calibration. Configurations 16 through 23 are controls. The single-site follow-up uses 30 through 33. The derivative calculations have IDs $500+i$.

Each nonlinear raw file contains 41 rows with trial ID, tick and two blocks of 16 values. Each block records total action, real and imaginary first circular moments along X and W, sums of action times the squared periodic field per unit drive and its longitudinal and transverse derivatives, then the real and imaginary parts of each detector and its longitudinal derivative. The field template columns are computed only on vacuum launches. In single-site files the narrow aperture columns contain the directly measured angular coefficient and zero derivative. The action sums omit the common spatial volume element, which cancels in ratios.

Derivative raw files store two blocks of 32 entries after ID and tick. Each block contains three groups of eight reals giving the real and imaginary parts of the X and W circular moments and the two detector signals at orders 0, 1 and 2 in source strength. The remaining eight entries contain derivatives of both vacuum detectors with respect to longitudinal location, total action at each order, and one unused zero. Single-site derivatives with respect to detector position are set to zero.

The main score in results.json covers every primary and control run. The audit independently constructs the complex beat and checks a variant of the displacement correction and the vacuum drift weighting. The file derivatives.json includes complete perturbative time traces and prospective scores. The coefficients.json audit checks conservation separately at each order and compares traces. The file site.json gives the supplemental local experiment. The no-argument entry points above never start simulations.

## Fresh acquisition

For a separate acquisition copy all scripts, CUDA sources, include files, hashes, protocols and prior.json into a scratch directory without raw files or acquisition logs. The driver skips existing raw files. Use an authorized SSH host. The original runs use the cloudml alias, select only CUDA_VISIBLE_DEVICES=1 and build a temporary binary with nvcc -O3 -std=c++17 -arch=native on an NVIDIA M403. A different host or GPU requires recording changes to the checked driver and its local hash. Numeric low bits may vary by device or library.

```sh
python3 build.py
python3 perturb.py
python3 build_site.py
python3 settings.py > acquisition.log 2> device.log
python3 taylor.py > derivative.log 2>&1
python3 site.py --generate > site.log 2> site_device.log
python3 run.py
python3 audit.py
python3 compare.py
python3 coefficients.py
python3 figure.py
```

The three source generators recreate the supplied sources from the R85 solver original.cu and the supplied extensions. The log acquisition.log is the vacuum matching record used by the independent derivative driver. Its settings and measured speed histories are checked before each derivative run. That driver does not inspect driven phases or displacements. The counter-harmonic coefficients are obtained from the same matched inputs. The single-site driver combines acquisition and scoring for those four pairs. The inherited R85 helper files expose functions via imports. Use the entry points listed above to avoid running the earlier experiments.

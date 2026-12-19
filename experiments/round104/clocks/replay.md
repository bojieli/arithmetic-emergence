# Reproducing the long-wave study

From this directory, use a recent Python 3 with standard library support and a C++17 compiler. The original local environment used Python 3.15 on macOS. Archived-data scoring needs no GPU or network. Figure export uses rsvg-convert.

```sh
shasum -a 256 -c protocol.sha256
shasum -a 256 -c plane.sha256
shasum -a 256 -c squared.sha256
shasum -a 256 -c interference.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 plane.py
python3 squared.py
python3 audit.py
python3 interference.py
python3 check_plane.py
python3 figure.py
```

The primary protocol, localization driver and temporal predictions were hashed before any R104 simulation. The reduced solver was hashed before its first run. The supplemental squared-frequency comparison followed the extended-wave result and preceded all localized R104 measurements. These are local provenance records without independent time attestation. Scoring, figures and independent checks were developed during the study.

## Data

The localized launch order appears in settings.py. For setting $i$, identifiers $10i+j$ with $j$ from 0 to 4 are successive vacuum attempts. The final vacuum is the reference. Suffixes 5 and 6 give the positive and negative drives. Configurations 0 through 11 form the primary grid, the last six vary volume and observation time. The result file retains each matched launch, earlier attempts, both detectors and both intervals. Band predictions in forecast.py use the inherited transfer functions imported from polar.py.

Each raw file contains an initial row and one row every eight ticks. Rows start with identifier and tick, followed by two blocks of 16 numbers. Each block contains total action, real and imaginary first circular moments for X and W, three action-weighted sums for the squared field template and its W and X derivatives, then real and imaginary parts of broad detector, detector derivative, narrow detector and derivative. Only the vacuum trial records the template sums. Their common spatial volume factor cancels in ratios. Detector derivatives are retained for reproducibility and do not enter the reference-path score.

Each wave file records trial, tick, four blocks of four reals giving complex f and g from the reduced equations, then the ordinary field averaged over eight ticks. The block order is standing harmonics 1 and 2 followed by harmonics 1 and 2 at the fundamental wave number. Drive signs use separate files. The actual source amplitudes and run ordering are defined by plane.py. The small independent validation in check_plane.py compiles an executable in a temporary directory and runs a separate full real-field calculation.

## Fresh acquisition

Use a separate directory containing the scripts, source files, prior.json, protocols and protocol hashes, with no raw or wave files. Existing acquisitions are skipped. For the extended runs only, execute the following locally.

```sh
python3 plane.py --generate
python3 check_plane.py
```

The localized solver uses an SSH alias cloudml, CUDA_VISIBLE_DEVICES=1 and nvcc -O3 -std=c++17 -arch=native on an NVIDIA M403. The driver builds in a unique temporary directory and collects standard output. Use an authorized host and record configuration and hash changes for any different environment. Bitwise identity on another platform is not assured.

```sh
python3 build.py
python3 settings.py > acquisition.log 2> device.log
python3 build_taylor.py
python3 extra.py > extra.log 2>&1
python3 run.py
python3 squared.py
python3 audit.py
python3 interference.py
python3 figure.py
```

The first command reconstructs force.cu from the included original.cu. The inherited helper modules expose functions via imports. Use only the entry points listed here when reproducing these results.

The additional driver extra.py runs only supplemental controls. IDs 300–302, 310–312, 320–322 and 330–332 are amplitude or sign repeats, each ordered vacuum, positive and negative drive. IDs 500–511 are Taylor-coefficient calculations. Each derivative row contains ID, tick and two blocks of 32 numbers. In each block the first three groups of eight reals are X and W action moments and wide and narrow complex projections at successive source orders. Four detector-derivative entries and three action totals follow, then an unused zero. The derivative calculation uses matched vacuum histories recorded in acquisition.log or the launch settings saved by run.py. The external field profile and response are computed from the equations. These controls were specified after the first small-volume data.

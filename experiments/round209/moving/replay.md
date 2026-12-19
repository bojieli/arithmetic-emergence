# Reproducing R209

## Offline score packages

From this directory run `sh replay.sh scores` with standard Python 3. Each package checks hashes and recomputes the measurements in its own directory. No remote access or external Python package is needed. The compact versions include only their stated subsets.

* [release](release/README.md) covers the full-charge observer on ten d2 L90 lattice records, plus the free d8 L120 observer tests at nominal speed .20.
* [checks](checks/README.md) covers local free d8 L120 at .20 and .35. Run `sh replay.sh noise` from this directory for the paired receiver-noise experiment.
* [registration](registration/README.md) consumes the sibling checks package and tests the full stationary library without the initial age bracket. Its branch certificates use rational arithmetic on the measured binary values.

* [wired](wired/README.md) consumes checks and adds finite-delay displacement-only readouts plus all axial sphere inventories on the same trajectories.

The longer command `sh replay.sh all` recomputes the full analysis from the stored data, including cases beyond the smaller packages. It replaces analysis JSON files in this working directory and local. No simulation or network access is triggered. Python 3.11 or newer and system LAPACK with LP64 symbols are recommended for the full study. The eigensolver wrapper uses Accelerate on the original macOS host. The score-only releases avoid LAPACK entirely. Noise counts are deterministic on the original interpreter. Floating-point differences may affect exact equality of a real-valued output across platforms.

## Spectral reconstruction

Run the commands below in a fresh working copy containing the sources and protocol files, recipe.json in both directories and no cached output. The included .cpp and .cu files are complete. Generation scripts build.py and local/build.py explain how they were derived from the common templates. They are unnecessary for replay. A C++17 compiler, Python and LAPACK are required.

```sh
python3 spectra.py 0 1 2 3 4
python3 run.py free
python3 transport.py
cd local
python3 profiles.py 0 1 2 3 4
python3 inspect_local.py free
python3 refine.py
python3 enclosure.py
python3 scores.py fine finebox
python3 phasecheck.py free fine
python3 variation.py ideal free
python3 covector.py free
python3 register.py free
python3 certificate.py free
python3 noise.py free
python3 causal.py free
python3 inventory.py
python3 pathscore.py free
python3 figure.py
```

Mode powers in free.cpp form the projected axis signal and integrated moments. The independent sphere.cpp reconstructs all required sites and uses Parseval denominators. The scripts cache .spec, .ball, .probe, .spheres and .axial by case. The d8 L120 full sphere sequence uses 900 separate field syntheses, typically tens of minutes on one CPU core. The optional axial census in inventory.py performs another 900 syntheses and checks agreement with the direct sphere sums. It can take more than an hour on one core. The primary five-sample sphere records use physical timestamps as keys. The dense local records use integer indices in tenths. The aperture .probe records include a line for each calibrated sample from 27 to 42, with raw lattice tick, real and imaginary canonical displacement and momentum on the axial positions in ±4.5. Records contain coherent transverse projections, while sphere sums use unprojected fields.

## One fresh direct CUDA trajectory

In this directory run `python3 inputs.py d2L90boostp200g32 run-example`. This produces a new directory containing the CUDA source, case configuration, complete launch table and magnetic cell projections. To reproduce a local aperture trial use `python3 inputs.py d4L60boostp350g32 run-local --aperture`. The dry preparation of the input files is offline. Use a CUDA host with an appropriate available device and double precision. The largest m=1200 runs use at least 72m³ bytes plus reductions and allocation overhead. The acquisition scripts checked for over 123448 MiB free on that grid. A d2 L90 case uses m=900. The d8 L120 configurations are spectral only.

In the generated directory on that host, expose exactly one assigned GPU to the process. On hosts with several devices set CUDA_VISIBLE_DEVICES to the allocated index before running the command pair. The program exits if several devices are visible.

```sh
nvcc -std=c++17 -O3 -arch=native clock.cu -o clock
./clock <launch.txt >trajectory.txt
```

The program reads cell.txt from the same directory. Save the resulting trajectory in a fresh analysis copy with its case name and .txt extension, together with the generated configuration JSON. A case name encodes d, L, rest or spectral preparation, velocity sign with its magnitude in thousandths, and γ in thousandths. Use the local subdirectory for the aperture runs. The command `python3 inputs.py` with a nonexistent case and a target folder reports known case labels. A matched stationary run and matching free spectral records are needed to score a moving run. The local d2 replay also expects the global direct records. Each direct file has a D record per output time with total moments, detector signals and unprojected sphere weights. Aperture runs add L records for the stationary calibration interval with the same complex data as .probe plus sphere fractions for every possible axial center in ±4. The guard prints STOP if the inferred affine bound is violated.

The original acquisition utilities submit.py, schedule.py, local/send.py and local/schedule_local.py are host-specific, with a particular SSH alias, assigned CUDA device and dated stop time. They are not needed for local CUDA acquisition. No GPU launch is part of the offline replay. For numerical comparisons use the thresholds in the protocols. Full-precision trajectories can differ across hardware and compilers.

The coupled directory is self-contained for rescoring 15 selected direct aperture trials. Its README describes the retained inputs. The top-level scores and noise commands also run this directory. The all command regenerates local/audit.json from full direct and free trials. The blind folder contains an independent experiment with displaced launches and a separate replay.

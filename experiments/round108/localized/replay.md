# Reproduction

Run all commands from this folder. The measurement files are sufficient for offline replay. The numerical analysis uses Python 3 and its standard library, with a C++17 compiler for the independent spectral calculation. The image export also uses rsvg-convert.

## Offline

~~~sh
set -e
for manifest in protocol reciprocity variation overlap spread data
do
    shasum -a 256 -c "$manifest.sha256"
done
python3 run.py
python3 variation_score.py
python3 overlap_score.py
python3 kernel_check.py
python3 audit.py
python3 spectral.py
python3 spread.py
python3 bounds.py
python3 adjoint.py
python3 figure.py
~~~

The manifests are local integrity records. They supply no third-party timestamp. The primary specification is [protocol.md](protocol.md). [reciprocity.md](reciprocity.md) follows the smallest four primary pairs, and [source_check.md](source_check.md) follows the first derivative pilot. [spectral.md](spectral.md) and [spread.md](spread.md) describe subsequent energy diagnostics. The latter follows all primary outcomes and one derivative pilot. The interval enclosure is a further analytic check.

The output files are results.json, variation.json, overlap.json, kernel.json, audit.json, spectral.json, spread.json, bounds.json, adjoint.json, clocks.svg, clocks.png, energy.svg and energy.png. The exact outputs can differ in the final digits with another math library. The interval calculation uses decimal coefficients from the saved calibration. The spectrum code invokes a local C++17 compiler in a temporary directory. The graphics depend on local fonts. Scoring does not require a remote connection.

## Full acquisition

Run only in an authorized environment on a copy with the measured raw files separated from the scripts. The acquisition scripts skip existing raw files. On this system the host alias is cloudml and only GPU 1 is selected. Each task compiles CUDA C++17 in a unique temporary directory, runs in double precision and removes its own remote source and binary. Each invocation uses a single GPU. The experiments used an NVIDIA M403 with approximately 140 GiB of device memory. The largest production box contains 600³ visible sites, each with five real fields per time slice. The simultaneous triplets require substantially more memory than a single trajectory.

~~~sh
set -e
python3 build.py
python3 build_variation.py
python3 build_overlap.py
for manifest in protocol reciprocity variation overlap spread
do
    shasum -a 256 -c "$manifest.sha256"
done
python3 kernel_check.py --generate
python3 settings.py
python3 variation.py
python3 overlap.py
~~~

After acquisition use the offline scoring commands. The original data manifest applies to the saved outputs only. The generator scripts reconstruct the CUDA sources from the saved baseline and increments. The launch file supplies the measured R104 no-drive launches, frozen before this experiment. The primary entry point is settings.py. The older single-case utilities in base.py, cases.py and launch.py supply shared functions and constants.

## Raw records

Each text row starts with an integer run identifier and a zero-based tick. Geometry indices 0 through 11 use the three box sizes in increasing order and the four increasing speeds in each box. Indices 12 through 14 are the mirror, half-strength and weak-wave controls for index 4. Indices 15 through 17 make the same changes to index 7.

* **Primary runs** use identifiers ten times the geometry index plus 0 through 5. The first three runs have positive coupling and the last three zero coupling. Within each group the sources are zero, positive and negative. Each row every eight ticks has two 20-value blocks. The fields are action, complex circular moments in X and W, action sums against the field and W and X derivatives, broad complex signal and its path derivative, narrow complex signal and derivative, cosine-weighted X gradient, filtered field, nominal field and nominal X gradient. Background columns are populated on the zero-drive runs. The exact ordering is in settings.py.
* **Derivative runs** use 300 plus the geometry index. They record two blocks of 40 values per tick, including vacuum and derivative actions, phase and momentum responses, independent source terms for the identities, and circular and detector readouts every eight ticks. The correspondence between columns and formulas is in variation.inc and variation_score.py.
* **Nonlinear triplets** use 400 plus twice the geometry index with an additional one for the zero-coupling control. Each tick records the sum of the source density and its sums against the filtered field, filtered gradient and unfiltered field. The active coupling supplies these columns. Every eight ticks, two additional 20-value blocks each record three sets of action, momentum, complex overlap and complex circular X moment, plus two unused entries. See overlap.inc and overlap_score.py.
* **Kernel check** uses kernel.txt from a separate mixed state on a 20³ lattice. The CPU scorer computes a direct force and a finite-difference derivative of the potential.

The files store measured moments rather than full three-dimensional field snapshots. Rerunning arbitrary new detector projections requires another acquisition.

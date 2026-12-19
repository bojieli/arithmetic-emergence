# R133 reproduction

Work from the directory containing this file. The supplied raw data suffice for an offline replay. Use Python 3 with its standard library, a C++17 compiler for the independent calibration and spectral tests, and rsvg-convert for the illustration.

~~~sh
set -e
for m in upstream protocol data
do
    shasum -a 256 -c "$m.sha256"
done
python3 prepare.py --verify
python3 kernel_check.py
python3 run.py
python3 checks.py
python3 energy.py
python3 figure.py
~~~

These generate kernel.json, results.json, checks.json, energy.json, responses.svg and responses.png. The raw records and launch file remain untouched. Running prepare.py without --verify rewrites the launch file and belongs only in a new working copy. Last digits can differ across numerical libraries. The hashes are integrity records without third-party timestamps.

The unmodified copies symbol.py and reference.cpp are run.py and check.cpp from [R129/active](../../round129/active/report.md). Only the Python symbol functions are called by the present chain. The C++ reference documents the full five-real-counter law. The copy base.cpp is spread.cpp from [R108/localized](../../round108/localized/report.md). Its Hermitian Jacobi helper is reused in calibrate.cpp. The launch parameters in schedule.json were fixed using calibrate.cpp. The solver packet.cu evolves the direct counter-Fourier projection of the reference equation, including the ordinary field. The CPU check evaluates the full five-real-field operator independently on test fixtures.

## New acquisition

Use an authorized environment with GPU resources. In a separate copy without the measured kernel.txt or raw files, run the commands below. The original host alias is cloudml. Only GPU 1 is selected. Every process compiles the CUDA code in an isolated temporary directory and removes its own source and executable. The original runs used an NVIDIA M403 with approximately 140 GiB of memory and double precision. Existing measurements are skipped. The original driver used --bounded to stop launching before a machine deadline. Omit it for later work.

~~~sh
set -e
python3 acquire.py --kernel
python3 kernel_check.py
python3 acquire.py
~~~

Then run the offline scoring commands. The original data hash applies only to the archived outputs. The [free two-packet experiment](free/protocol.md) has a separate schedule, solver and instructions.

## Record layout

File rawI_B.txt uses geometry index I from schedule.json. B is 0 for the one/four density and 1 for full density. Each file holds three histories in order of zero, positive and negative prescribed field amplitude. There are 33 readouts at intervals of 0.8. The identifier equals ten times I plus three times B plus the zero-based history number.

Each line starts with identifier, zero-based sample index, maximum scaled field bound and maximum ordinary residual across all time steps. Two blocks of 12 values follow. In each block the order is action, cosine and sine moments of action along X and W, raw transverse momentum, real and imaginary detector signal, action sum against ordinary residual, squared amplitude and its cosine and sine X moments. All sums are over visible X,W sites without a cell-volume factor. The common conversion factors cancel in the reported ratios.

Kernel test records give the test identifier, flat index, ordinary residual and real and imaginary parts of both harmonics following one update. The original solver can be rerun for different projections. Full-volume snapshots at all times are not retained.

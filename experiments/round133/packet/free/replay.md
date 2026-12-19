# Reproduction of the unforced encounter

Run from this directory. The recorded data replay offline with Python 3 and its standard library. Use a C++17 compiler for the optional independent speed calibration and rsvg-convert for the chart. Keep the original relative layout under round133/packet. The test is a supplement to the [held-field experiment](../report.md) and reuses its exact force routines.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 prepare.py --verify
python3 run.py
python3 audit.py
python3 figure.py
~~~

The outputs are results.json, audit.json, exchange.svg and exchange.png. The local manifests have no third-party timestamp. The schedule file contains the actual prepared launches. The C++17 verification recalculates the wave numbers, branch frequencies and velocities. Different arithmetic libraries can affect last digits.

## Solver and inputs

The script design.py constructs calibrate.cpp and prepare.py from the corresponding parent scripts by changing the X envelope and the experimental geometries. The adjacencies, wave number conventions, temporal transfer and calibration method stay fixed. The script build.py copies the field preparation and update kernels from ../packet.cu, replaces the initial data and adds the measurement kernels in free.inc. The copy symbol.py is the unmodified R129/active/run.py also supplied with the parent experiment. The parent kernel comparison against a full real five-counter calculation is in ../kernel.json. All acquisition sources and their parent dependencies are listed in protocol.sha256.

Each free run contains three independent histories. The identifier is twice the geometry index plus 0 for the one/four density or 1 for the full density. Each row of rawI.txt begins with the identifier, tick and four per-tick sums from the isolated histories. They represent the action-weighted source field, action-weighted field derivative, overlap phase integrand before its minus sign and the impulse integrand with its sign. Integration uses all ticks preceding an observation, with the macroscopic step and division by initial action applied in the scorer.

Every 4n ticks, six peak statistics follow, giving a bound on normalized real amplitudes and the peak ordinary amplitude for the probe, source and joint field. The next 36 values are two blocks of eighteen for probe and source. Each block gives two actions, two raw transverse momenta, complex symplectic overlap, two circular X moments, two complex detector signals and two circular W moments. Each pair contains the isolated and joint values. The four final numbers are the three ordinary momenta including the factor two, and the summed difference of the joint ordinary field from the isolated contributions. These records contain moments rather than all space-time field snapshots.

## Acquisition

For a fresh acquisition use a copy with no raw measurement files. Existing records are skipped. The host alias cloudml and GPU index 1 identify the original authorized environment. A CUDA C++17 compiler and enough memory are required. The original NVIDIA M403 had approximately 140 GiB. The largest run uses a 12800 by 12800 grid for each of three histories. CUDA sources are compiled and executed in isolated temporary directories removed at exit.

~~~sh
set -e
python3 design.py
python3 build.py
python3 prepare.py --verify
python3 acquire.py
~~~

The original campaign used --bounded to limit new launches before the machine deadline. Omit this flag for later replay. Repeat the offline scoring commands after acquisition. The previous data manifest covers the supplied records only. The [translation derivative rerun](translation/protocol.md) has a separate measurement script and manifest.

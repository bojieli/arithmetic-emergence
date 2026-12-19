# Reproduction

## Stored measurements

Run in this directory using Python 3. The optional plotting command needs rsvg-convert.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c scoring.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 review.py
python3 figure.py
python3 portable.py
~~~

The scalar scores are in results.json. The portable checker repeats the main scoring in a temporary directory from the bundled files and compares the results. It requires no external dependencies beyond the Python standard library. The measurements and detector use the [R198 protocol and definitions](../../round198/ledger/methods.md). The exact list of new conditions is in schedule.json. Reference records are copied into anchors from the matching R198 runs. Local manifests give integrity checks without an independent timestamp.

## Five-site test

Run python3 cell.py and python3 cell_certify.py. The first uses 100-digit decimal arithmetic and two central-difference increments, $10^{-20}$ and $10^{-24}$, to compute the directional Hessian of the scalar nonlinear potential. The second uses the analytical second derivative and 80-digit interval arithmetic with outward rounding. Both are independent of the CUDA measurements. The interval calculation includes the [R198 bound on the free-energy power series](../../round198/ledger/exact.md). Individual results are in cell.json and cell-certified.json. This interval test covers the five-cell formula at n=4. It does not certify floating-point results on macroscopic packets.

## Acquisition

The source files are included. Use python3 prepare.py --verify with a C++17 compiler to check the launch calibration. In an authorized CUDA environment, use an independent copy of this folder without raw data to run python3 compile.py and python3 acquire.py. The launcher only uses GPU 1 of cloudml. It compiles the kernels in a fresh temporary folder and streams cases in order with one process. The original --bounded flag prevented starting large grids close to a machine deadline. It should be omitted for subsequent runs.

The optional code generator build.py constructs ledger.cu, compile.py, acquire.py and scorebase.py from the sibling R198 files, adding the measurement kernels from shadow.cuh. The measurement kernels read the state at a strobe. The integrator does not read their outputs. The measured transfer and flux equations are unchanged.

Each rawI.txt matches the R198 layout, except that at report ticks the following seven numbers are inserted immediately after the twenty ordinary sums. There are two nonlinear terms of the correction from the directional Hessian and angular gradients, two free terms from the spatial Hessian and angular gradients, one instantaneous quadratic density diagnostic at the centered displacement, then the nonlinear and free terms from ordinary gradients. The first four and the last two use unweighted spatial sums of the modified-Hamiltonian coefficients. The scorer multiplies by $h^2$ for area, and separately by $h^2/4$ to obtain the correction to energy per physical time.

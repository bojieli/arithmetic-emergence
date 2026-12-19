# Reproduction

## Recompute the scores

From this directory use Python 3 with its standard library. Keep the sibling R133 folder in the same repository. A C++17 compiler is needed only to repeat the launch calibration, and rsvg-convert to render the PNG.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c scoring.sha256
shasum -a 256 -c data.sha256
python3 prepare.py --verify
python3 run.py
python3 review.py
python3 figure.py
~~~

The primary result is results.json. The figure script writes flux.svg and flux.png. The group summaries retain every trial. Some groups overlap and repeated cases at the same launch are deterministic checks. The reported medians and maxima characterize this grid only. The protocol manifest was made before launching acquisition. The scorer was implemented afterward, with the first 19 paired measurements already available by its completion. The bounds and principal analyses are specified in the protocol. These local digests do not constitute a third-party time stamp.

## Full acquisition

The original run was launched remotely in double precision on an NVIDIA M403 at GPU index 1. In an authorized environment with an available CUDA compiler and compatible host alias, make a separate copy with no raw files and run the following commands.

~~~sh
set -e
python3 build.py
shasum -a 256 -c protocol.sha256
python3 prepare.py --verify
python3 acquire.py
python3 run.py
~~~

The builder reads only the R133 matrix files listed in the manifest and emits free.cu, acquire.py and one.py. The launcher transmits the source and one line of parameters over SSH to a new temporary directory on cloudml, exports CUDA_VISIBLE_DEVICES=1 and removes the compiled files after each run. The original acquisition included --bounded to stop new runs near the allocation deadline. Omit the flag in later independent acquisitions. The script skips files already present. Numerical reductions and transcendental functions can differ across devices.

## File structure

For geometry i in schedule.json, raw(2i).txt is one/four and raw(2i+1).txt is full. Each line starts with file index and tick. The next four values are the isolated-source ordinary integral, transverse derivative, phase and impulse kernels from the R133 free experiment. The following four are the same quantities for the diagnostic wave driven by isolated-source intensity. The probe launch action supplies the normalization.

Every 4n ticks, including start and finish, the row contains 51 additional values. The first six are global maxima over the run for the three histories, two values per history. The next 40 are unchanged from the [R133 free records](../../round133/packet/free/replay.md). The final five are isolated-source axial two-slice momentum, current norm, one/four bond strength, full spatial strength and previous norm. The stored axial velocity of the isolated source is the slope of its circular action center. During mixtures it does not necessarily characterize the motion of each component.

In the R163 reuse of one.py, source velocity error is calculated against zero. For this study that field is only a diagnostic and does not supply a validity cutoff. The traveling source center is intentionally free to move. The broad source detector also uses its original template. Only the probe broad amplitude enters the signal threshold. The primary phase is the matched global comparison with the isolated probe.

## Detached check

For a copy of this directory alone, use python3 portable.py. It builds a temporary workspace, restores the external builder inputs from the included inputs directory, verifies the three frozen manifests, runs the unchanged scorer, and checks the result against results.json. It reports byte identity separately from numerical agreement. This check uses only the Python standard library.

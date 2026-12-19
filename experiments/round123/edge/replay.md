# Offline replay and GPU acquisition

Work in the directory containing this file. The saved measurements and local dependencies are sufficient. The offline analysis needs Python 3 with the standard library and rsvg-convert for the chart. A C++17 compiler is necessary only to independently recompute spectral amplitudes or for new acquisition.

~~~sh
set -e
for m in baseline protocol reference data
do
    shasum -a 256 -c "$m.sha256"
done
python3 prepare.py --verify
python3 analyze.py
python3 check.py
python3 figure.py
~~~

The outputs are results.json, check.json, edge.svg and edge.png. Exact last digits can differ across numerical libraries. The momentum in results.json is divided by initial action unless explicitly aggregated in the summed impulse traces. The phase factor in each row is measured phase divided by the signed prediction using the bare coupling, the unforced single-mode frequency and the vacuum action-weighted field integral. Reported relative prediction errors divide the prediction by the measurement before subtracting one. The estimated vacuum frequency nu includes the specified upper-band winding correction.

## Dependencies

The archived files in baseline/ are copies of R108/localized/force.cu, variation.cu, overlap.cu, spread.cpp, forecast.py, launch.py, settings.py, run.py, variation_score.py and overlap_score.py. The unchanged prior.json, launches.json, cases.py, base.py, design.py, response.py and lapse.py are also copied from [that study](../../round108/localized/report.md). The original calibrated launch file supplies three stationary configurations. No remote access is needed for the comparison to R108. The reference file (`reference.json`) stores the six stationary LL component measurements and upstream hashes. To regenerate it optionally, place the R108 results.json, overlap.json and spread.json at their original locations relative to this directory and run python3 reference.py. This optional regeneration requires the original precision to reproduce the reference hash.

The script build.py verifies the baseline and reconstructs the modified sources. It adds the upper-band indicator, demodulation and spatial partner transform without changing the force. The prepare.py script compiles spread.cpp in temporary storage, adjusts the temporal eigenvectors and matches the complete linear energy of each component. The checked-in schedule.json is the frozen input for every measured run. Recomputing the spectral calculation with --verify leaves this input unchanged. Protocol hashes are local integrity records and have no third-party timestamp.

## Acquisition from scratch

Use a separate working copy with the measured raw files removed from that copy. Existing raw files are skipped. The original machine used the host alias cloudml and only GPU 1, an NVIDIA M403 with approximately 140 GiB memory. Use only an authorized environment with sufficient device memory. The numerical evolution runs in double precision on one GPU. Each run compiles the CUDA C++17 source into a unique remote temporary directory, reads the resulting moments and removes its temporary files.

~~~sh
set -e
python3 build.py
python3 prepare.py --verify
python3 acquire.py
~~~

The original campaign passed --bounded to acquire.py to prohibit launching new work near the machine deadline. Omit this flag for later acquisitions. Run analyze.py and check.py on the acquired data. The original data manifest refers to the saved records and can be sensitive to hardware-dependent floating-point differences.

## File format

Geometry indices 0–2, 3–5 and 6–8 correspond to visible box sides 72, 96 and 120. Each size runs HH, HL and LH, with the first letter describing angular harmonic 1. H denotes the checkerboard partner. The three separate controls on index 0 are mirror, half strength and equal unscaled launch amplitude at indices 9–11.

* File rawN.txt uses N equal to ten times the geometry index plus 0, 1, 2 for zero, positive and negative drive at active coupling. Add three for zero coupling. The two angular blocks record action, circular moments, weighted fields, detector signals and derivatives every eight ticks. See settings.py.
* Add 300 to the geometry index for the tangent history. Each angular block has 40 entries per tick. See variation_score.py.
* The nonlinear triplets use 400 plus twice the geometry index at active coupling, and one more at zero coupling. Source sums are recorded every tick and overlaps, momenta and position moments every eight ticks. See overlap_score.py.

Each text line begins with the identifier and tick. The [R108 format guide](../../round108/localized/replay.md) gives the shared record conventions. The archive contains measured moments and the complete solver, without full-volume snapshots at every tick.

## Supplemental full-cadence runs

Use python3 dense.py on the saved files to regenerate dense.json. Verify the additional design and code with shasum -a 256 -c dense.sha256. In a new acquisition copy run python3 build_dense.py and python3 collect_dense.py after building the base sources. The supplemental solver records every tick, dispenses with the independent source-only diagnostic fields and replaces block entries 5, 6 and 7 by total squared amplitude and its X circular moment. Add 500 to the original individual run identifiers. The collection covered both mixed assignments at the first two sizes with both couplings and all three drive signs. The CUDA compiler can report an unused auxiliary gradient variable in this variant.

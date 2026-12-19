# Replay

Run `python3 gap.py` and `python3 run.py` in this folder. Run `python3 run.py` separately in spatial. Standard library Python suffices. The trial files follow [R110's record layout](../../round110/clockmatter/replay.md) with the measured source after saturation or filtering in column 18. The unweighted wLw remains in column 17. Amplitude and width ratios are relative to launch. Zero controls at 500 and 540 use R96/core/reference0.txt and R90/persistence/packet7.txt, independently checked against overlapping zero-coupling records in R110/clockmatter. Other zero controls are fresh.

Independent potential gradient checks for the site and filtered laws are in [R110](../../round110/clockmatter/audit.py). They use a separate scalar topology implementation. The saturated solver and the filter use different CUDA implementations of the same spatial graph. All are double precision without fast math.

For new GPU records, copy this study and its spatial folder to a fresh directory under round113 preserving the source files, reference files and protocol manifests. Exclude timed case records (*.txt, *.part) to avoid mixing runs. Reserve physical CUDA index 3 via SSH alias cloudml with more than 76,000 MiB available and /usr/local/cuda/bin/nvcc. The scripts restrict access to that physical index. Repeat in order.

    python3 gpu.py 0 1
    python3 long.py 2 3
    python3 gap.py
    python3 run.py
    cd spatial
    python3 gpu.py
    python3 run.py
    python3 moments.py

build.py and spatial/build.py document the source transformations. In the spatial directory the CUDA symbol radius carries the switch between F=I (0) and F=T (1). There is no amplitude saturation in that test. In the main directory the same symbol denotes R=1. The configurations are in each trial JSON file.

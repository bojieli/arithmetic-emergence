# Replay

From this folder run `python3 audit.py` for the independent scalar potential checks and `python3 run.py` for archived records. Python standard library only. The latter checks the original frozen files and uses the shared R96/core observations as references. To regenerate the expensive GPU records, copy the source files, reference.json, *.inc, *.md and protocol.sha256 and control.sha256 to a fresh working directory within round110. Use a configured SSH alias cloudml with CUDA-visible physical index 3 reserved, at least 76,001 MiB free, and /usr/local/cuda/bin/nvcc. The scripts set CUDA_VISIBLE_DEVICES=3. Use the following commands in order.

    python3 gpu.py
    python3 extended.py 0 1 2 3 4
    python3 small.py
    python3 cgpu.py 1 2 4 8
    python3 audit.py
    python3 run.py

The checked-in .cu files suffice. build.py and mkcontrol.py record how they were derived. Each .txt is plain space-separated double precision except id and tick. Column numbers from zero are 0 run id in batch, 1 tick, 2 wrapped center, 3–4 real and imaginary signal, 5 integrated counter variance, 6 integrated squared variance, 7 transverse second moment, 8 cylinder variance, 9 first harmonic power, 10 centered axial second moment, 11 circular resultant before normalization, 12 inner cylinder variance, 13–14 total and core signed action, 15–16 neutral mean displacement and mean square displacement, 17 raw spatial mean wLw, 18 mean S² or the maximum negative curvature magnitude in the controls, 19 largest absolute local neutral displacement, 20 largest absolute field, 21–22 positive and negative parts of the extrema of S. The latter maxima start at zero. Neutral quantities subtract the independently advanced checker except for S itself.

The impulse diagnostic uses the nominal checker tangent sequence e=(1,r,r,1) repeated with r=1+.04 f′(A). It reports eₙ₋₁ Xₙ−eₙ Xₙ₋₁ for X the mean neutral displacement and its direct source contribution .04γ Σ eⱼ mean(Mⱼ) from j=0 to n−1. Other forces, finite field amplitudes and numerical detuning can all contribute to the difference.

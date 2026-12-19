# Reconstructing the study

Run `python3 audit.py`, `python3 bound.py`, `python3 aperture.py` and `python3 run.py` here using standard library Python. The subfolder reversal contains its own run.py. Postprocessing reads archived scalar records in this directory and the matched site controls in R113/filtered. Long zero controls use R96/core/reference0.txt and R90/persistence/packet7.txt with overlapping fresh records in R110/clockmatter. The counter-independent checker is freely updated throughout. See the [R110 record layout](../../round110/clockmatter/replay.md). Here columns 17 and 18 are the mean bond density M and the mean b′(S)M before multiplication by γ.

The deferred GPU replay requires a **reserved** physical device 3 on SSH alias cloudml and /usr/local/cuda/bin/nvcc. CUDA_VISIBLE_DEVICES is set to 3 in the scripts. Run from a fresh sibling directory under round115 with the program files, protocol manifests, reference.json and reversal sources present. Do not include case *.txt or *.part files when generating new trajectories. The launcher skips completed records. The main CUDA code is bond.cu and build.py documents how its derivative was implemented from the original packet.cu.

    python3 gpu.py 0 1 2 3
    python3 audit.py
    python3 bound.py
    python3 aperture.py
    python3 run.py
    cd reversal
    python3 gpu.py e320_95_1 e320_60_1 e320_95_-1
    python3 run.py

For the reversal subexperiment, each row stores batch id, tick, even-site free checker, mean displacement, mean square displacement, mean raw bond density, mean weighted bond density, mean f(Pu), mean f(u), peak |u| and peak |Pu−checker|. Compare the shared fields on all common observation ticks. This denser diagnostic uses fresh evolutions, with no feedback from the measurements.

The optional size comparison is specified in [size.md](size.md) and now included in run.py. The full GPU replay needs about 92,000 MiB free for this largest case. The dated during.py file sequenced jobs across folders on the original reserved GPU. It is unnecessary for replay.

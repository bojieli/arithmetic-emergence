# Replay

Keep this folder beside round369/motion. The scoring code imports its run.py, and design regeneration imports prepare.py from there. Python 3 and NumPy are needed.

~~~sh
set -e
for i in protocol score data; do sha256sum -c "$i.sha256"; done
python3 diagnose.py
python3 details.py
~~~

In a separate copy use python3 patch.py and python3 prepare.py to regenerate the standalone CUDA solver and launch inputs. This command repeats the first trajectory with the assigned CUDA device.

~~~sh
nvcc -O3 -arch=native -std=c++17 diag.cu -o diag
head -1 jobs.txt | while read -r job args; do ./diag $args repeat.bin > repeat.dat; done
~~~

The original host launch script waits for the preceding study and enforces its own expiration. The data columns follow [the primary study](../motion/replay.md). Each associated binary file is a native little-endian float64 array with dimensions (number of samples,13,5,5,2). The axes after time are W offset −6 through 6 from the nearest integer center, transverse offset in the order center, X+5, X−5, Y+5, Y−5, then internal index 0 through 4, then field and centered momentum. The two profile binary files are distinct launch inputs.

The groups control, free, empty and disp repeat original motion cases. Light and heavy use amplitudes .8 and 1.2 with the scalar multiplied by the corresponding square. Narrow and broad change profile width to .85 and 1.15 times nominal. Seedhalf starts from half the scalar field. Rotlow and rothigh use .9 and 1.1 times the original momentum quadrature.

Run python3 sensitivity.py to reproduce the secondary ablations, alternative penalties and leave-one-training-record checks. Run python3 figure.py with rsvg-convert for the optional illustration. The trained values in results.json are frozen for the separate extended-duration comparison.

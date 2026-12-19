# Replay

Keep the sibling folders motion, diagnostic and persistence. Use Python 3, NumPy and SciPy. The primary data are the recorded trajectories and pilot speed summary. In a fresh copy run the following.

~~~sh
set -e
for f in protocol score confirmation data; do sha256sum -c "$f.sha256"; done
python3 score.py
python3 details.py
~~~

The optional design replay has three stages. First python3 design.py extract reads the original speed measurements from the diagnostic folder. Next python3 design.py pilot uses that information to generate 21 trial jobs, including three resting controls. Having run those trajectories, python3 design.py confirm uses the output files to choose six intermediate gradients. Only time, total first-harmonic action and its W first moment enter these calculations. Gradient roots can differ slightly across platforms. The original simulation files use the archived gradients.

For authorized local GPU replay compile the two CUDA programs, select the assigned GPU and run the jobs. The host-specific launch and confirmation scripts also contain the original expiration and predecessor dependencies.

~~~sh
nvcc -O3 -std=c++17 -arch=native motion.cu -o motion
nvcc -O3 -std=c++17 -arch=native diag.cu -o diag
while read -r name args; do ./motion $args > "$name.dat"; done < pilot_jobs.txt
while read -r name args; do ./diag $args 1 "$name.bin" > "$name.dat"; done < confirm_jobs.txt
~~~

The extra argument 1 leaves the profile width unchanged. All text files use the original motion format. The six confirmation binary files follow the diagnostic centerline format. The first field of a job name gives the preparation. The next number is the speed target multiplied by 100, with 0 denoting the stationary control. The last number is the pilot offset index −1,0,1, or 2 for the independent confirmation. The phase estimates use their own matched stationary traces. The comparison figure uses the same first moments and the same late interval.

Run `python3 extra.py` for optional post-hoc checks on measured speeds, phase coherence, acceleration differences and local time alignment. The figure can be regenerated with `python3 figure.py` if rsvg-convert is available.

Run `python3 lapse.py` to evaluate the secondary test applying the speed-only lapse to the full matched rest history.

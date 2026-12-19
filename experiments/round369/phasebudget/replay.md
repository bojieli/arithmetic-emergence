# Replay

Python 3 and NumPy suffice to analyze the archived fields. The phase decomposition does not call the CUDA solver.

~~~sh
set -e
for i in protocol score data; do sha256sum -c "$i.sha256"; done
python3 budget.py
~~~

In a copy with sibling motion and diagnostic folders, python3 patch.py and python3 design.py regenerate the CUDA solver and the design files. A new authorized local trial on the selected GPU can use the first job.

~~~sh
nvcc -O3 -arch=native -std=c++17 budget.cu -o single
nvcc -O3 -arch=native -std=c++17 -DFP64 budget.cu -o double
head -1 jobs.txt | while read -r job exe args; do "./$exe" $args repeat.bin > repeat.dat; done
~~~

The launch wrapper depends on the host path, deadline and predecessor marker. Each text measurement uses the primary motion format at every step. Each associated binary has shape (sample count,4,56,5) and native little-endian float32 or float64 depending on the precision field in plan.json. The four positions are floor(W) plus −1,0,1,2. At each center the first two slots give q and centered P, followed by 54 neighboring q values in axis order X,Y,W. Within each axis the offsets have magnitudes 1,4,5,6,9,10,11,14,16 and signs plus then minus. The final axis is the internal label index.

The summary key terms contains raw phase-rate contributions. Differential subtracts the matched rest contributions and divides by measured rest rate. Changes gives the change in the measured frequency contraction after the indicated force substitution. Altered uses the corresponding differential convention.

Run python3 verify.py to check the CPU force contraction against centered finite differences of the independently evaluated local Hamiltonian. The fixed random input is a numerical unit test, not a new dynamical trajectory.

Run python3 summary.py after scoring to list the signed terms and numerical residuals. The optional python3 figure.py requires rsvg-convert.

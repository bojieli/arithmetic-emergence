# Replay

Use Python 3 and its standard library. The optional figure uses rsvg-convert.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c score.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 summarize.py
python3 figure.py
~~~

The g6 and g7 files record the original law and reversed mean acceleration respectively. ref0 and ref2 preserve R296 measurements for matching signs. Each row includes case ID, amplitude row, elapsed periods, then eight complex Fourier coefficients as pairs of real and imaginary parts. The coefficients are current and predecessor slices at the three input frequencies and the spatial mean. Absolute normalization uses the ring length.

Each entry of results.json stores the five observed curves together in obs. Read obs[k] for the component compared with that entry's predictions. Index k=0,1,2 denotes each input, 3 the combined phase and 4 the displacement. The phase score uses the principal angular difference from the predicted advance. The code projects onto the positive temporal eigenvector on two successive slices and removes free propagation as in R296. The amplitude variable stores maximum absolute relative amplitude change.

The archived run.sh uses the original paths and expiration. For a fresh authorized local GPU acquisition with CUDA and cuFFT, choose an assigned device and supply a fresh Unix deadline in seconds. Repeat with the second input line for the reversed force.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o trial -lcufft
head -1 inputs.txt | ./trial "$DEADLINE" > repeat6.txt
~~~

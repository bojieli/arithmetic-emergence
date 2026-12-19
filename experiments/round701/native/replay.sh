set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
$py make.py
clang++ -O3 -mcpu=native -ffast-math -std=c++17 sim.cpp -o sim
./sim npair 1 .1 100000 >npair.txt &
./sim nsel 1 .1 100000 >nsel.txt &
wait
$py analyze.py >spectra.log
sed 's/round(1\/dt)/round(2\/dt)/;s/10\/h,150\/h/10\/h,150\/h,400\/h/' sim.cpp >fine.cpp
cp npair.bin fine.bin
clang++ -O3 -mcpu=native -ffast-math -std=c++17 fine.cpp -o fine
./fine fine 1 .05 100000 >fine.txt
$py fine.py >fine.log
$py coupling.py >coupling.log

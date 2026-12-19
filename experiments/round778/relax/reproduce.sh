set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" make.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math radial.cpp -o radial
sh panel.sh
"$py" score.py > results.log
"$py" satellites.py > satellites.log
"$py" resolve.py > resolve.log
"$py" forecast.py > forecast.log
./radial 1 .025 20000 800 0 Z.bin 400 0 >fine.raw 2>fine.snap
"$py" fine.py > fine.log
"$py" additional.py > taper.log
sh additional.sh
"$py" -c 'from score import run;run("untapered");run("taperonly")' >> taper.log
"$py" forecast.py untapered taperonly >> taper.log
"$py" package.py > summary.log
"$py" chart.py
"$py" interpretation.py > interpretation.log

set -eu
cd "$(dirname "$0")"
clang++ -O3 -ffast-math -std=c++17 solver.cpp -o solver
py=../../round417/relational/.venv/bin/python
"$py" run.py 969 .04004 .04 .03996 .02 .01 .005 .0025 .00125 .000625 .0003125 >969.log &
"$py" run.py 990 .04 .02 .01 .005 >990.log &
wait
"$py" run.py 1014 .04 .02 .01 .005 >1014.log &
"$py" run.py 985 .04 .02 .01 .005 >985.log &
wait
"$py" cross.py > cross.log
"$py" lower.py > lower.log

set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python3
clang++ -std=c++17 -x c++ -mcpu=native -DCPU -O3 -ffast-math move.cu -o pilot
task(){
 f=$1_$2_$3_$4
 $py init.py "$1" "$2" "$3" 2 "$4" | ./pilot "$3" 2 .2 "$4" >$f.dat 2>$f.log
 $py score.py $f "$3"
}
(task uniform boost 1 300; task uniform rest 1 300)&
(task linear boost 1 300; task uniform kick 1 300)&
wait

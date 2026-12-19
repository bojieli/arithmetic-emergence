set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
compile_walk(){
  clang++ -std=c++17 -O3 -ffast-math -mcpu=native "$1.cpp" -o "$1"
  "./$1" <init.bin >"$2"
}
"$py" prepare.py
compile_walk path paths.txt
"$py" score.py
"$py" summary.py >summary.txt
"$py" export.py
"$py" buffer.py
compile_walk buffer bufferpaths.txt
"$py" bufscore.py >bufscore.txt
"$py" flux.py
compile_walk flux fluxpaths.txt
"$py" fluxscore.py >fluxscore.txt
"$py" finite.py >finite.log
"$py" fs.py >fs.txt

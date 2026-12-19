set -eu
py=../../round408/clocks/.venv/bin/python
"$py" build.py
sha256sum -c freeze.sha256
if [ "${1:-}" = full ];then
 clang++ -std=c++17 -O3 -mcpu=native plateau.cpp -o plateau
 "$py" run.py >run.log
fi
"$py" score.py >results.log

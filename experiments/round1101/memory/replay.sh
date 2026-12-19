set -eu
py=../../round408/clocks/.venv/bin/python
"$py" prep.py
sha256sum -c freeze.sha256
if [ "${1:-}" = full ];then
clang++ -std=c++17 -O3 -mcpu=native bit.cpp -o bit
"$py" run.py >run.log
fi
"$py" score.py >scores.log

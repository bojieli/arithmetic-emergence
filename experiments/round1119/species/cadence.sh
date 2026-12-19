set -eu
py=../../round408/clocks/.venv/bin/python
sha256sum -c cadence.sha256
if [ "${1:-}" = full ];then
clang++ -std=c++17 -O3 -mcpu=native fast.cpp -o fast
"$py" dense.py >dense.log
fi
"$py" cadence.py >cadence.log

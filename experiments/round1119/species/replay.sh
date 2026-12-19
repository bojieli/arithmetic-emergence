set -eu
py=../../round408/clocks/.venv/bin/python
sha256sum -c freeze.sha256
if [ "${1:-}" = full ];then
clang++ -std=c++17 -O3 -mcpu=native field.cpp -o field
"$py" run.py >run.log
fi
"$py" score.py >results.log

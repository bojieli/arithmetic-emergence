set -eu
cd "$(dirname "$0")"
python=../../round408/clocks/.venv/bin/python
clang++ -O3 -std=c++17 response.cpp -o response
"$python" run.py >run.log
"$python" extra.py >extra.log
"$python" fit.py >fits.txt
"$python" direct.py >direct.txt
"$python" moment.py >moment.txt

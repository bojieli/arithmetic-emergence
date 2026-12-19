set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
for f in freeze.sha256 refine.sha256 micro.sha256;do shasum -a 256 -c "$f";done
"$py" generate.py
clang++ -O3 -ffast-math -std=c++17 dynamics.cpp -o dynamics
./dynamics < input.bin >data.log
"$py" summary.py >summary.log
"$py" check.py >check.log
"$py" special.py
./dynamics <special.bin >special.log
"$py" specialscore.py >specialscore.log
"$py" micro.py >micro.log
sh fine.sh

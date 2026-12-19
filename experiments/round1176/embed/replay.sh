set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
for f in freeze.sha256 same.sha256 combine.sha256;do shasum -a 256 -c "$f";done
clang++ -std=c++17 -O3 -ffast-math radial.cpp -o radial
./radial >radial.log
"$py" check.py > check.log
"$py" observer.py > observer.log
"$py" combine.py > combined.log

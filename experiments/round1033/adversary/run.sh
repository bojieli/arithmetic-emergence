set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
"$py" optimize.py > design.log
shasum -a 256 *.py *.npy *.npz design.log > freeze.sha256
clang++ -O3 -std=c++17 -Wno-return-type ../../round1008/joint/long.cpp -o long
for label in free null;do
 for q in l p;do
   "$py" verify.py "$q" "$label" 1 &
 done
done
for q in l p; do "$py" verify.py "$q" free .25 & done
wait

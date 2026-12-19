set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
shasum -a 256 -c freeze.sha256
shasum -a 256 -c alt.sha256
clang++ -O3 -std=c++17 -DCPU -x c++ xor.cu -o pilot
"$py" score.py > summary.txt
"$py" audit.py > audit.txt
"$py" transfer.py > transfer.txt
"$py" exact.py > exact.csv
"$py" posterior.py > posterior.txt
"$py" altscore.py > altsummary.txt
"$py" altcheck.py > altcheck.txt
"$py" mechanism.py > mechanism.txt
"$py" verify.py > verify.txt
"$py" altverify.py > altverify.txt
"$py" selected.py > selected.csv
"$py" jitter.py > jitter.txt

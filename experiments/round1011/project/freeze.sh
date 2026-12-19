set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
until [ -s 998minus.dat ] && [ "$(wc -c <998minus.dat)" -eq 12493000 ];do sleep 2; done
"$py" score.py >score.txt
shasum -a 256 998plus.dat 998minus.dat score.py score.txt >forecast.sha256
"$py" ../../round1003/screen/score.py >full.txt

set -eu
for x in go extra amptest outside outgoing sized; do sh "$x.sh"; done
export OPENBLAS_NUM_THREADS=1
python3 fit.py >predictions.txt
python3 latefit.py >periods.txt
for x in ampfit widefit pilotmatch outfit forward split; do python3 "$x.py" >"$x.txt"; done
python3 corrected.py > corrected.txt

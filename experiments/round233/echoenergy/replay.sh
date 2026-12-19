set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 fit.sha256 held.sha256
python3 estimate.py
sh reference.sh
python3 score.py >summary.txt
python3 fit.py >fit.txt
sh held.sh
python3 certificate.py >certificate.txt
shasum -a 256 -c replay.sha256

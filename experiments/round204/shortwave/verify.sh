set -eu
python3 analyze.py
python3 check.py
(cd ray;python3 score.py)
shasum -a 256 *.dat check.py replay.sh ray/*.dat ray/score.py >raw.sha256
shasum -a 256 results.json extra.json ray/ray.json >replay.sha256
sh replay.sh

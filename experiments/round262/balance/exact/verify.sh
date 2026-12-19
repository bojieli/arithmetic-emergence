set -eu
test -s flux.2.dat
shasum -a 256 flux.*.dat reference.json score.py >raw.sha256
python3 score.py
shasum -a 256 results.json >result.sha256
sh replay.sh

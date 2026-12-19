set -eu
cd "$(dirname "$0")"
sh run.sh
python3 score.py >summary.txt
shasum -a 256 -c replay.sha256

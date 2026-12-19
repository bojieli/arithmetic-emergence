set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
sh replay.sh
python3 separation.py
python3 summary.py
python3 separate_score.py

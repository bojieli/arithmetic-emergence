set -eu
cd "$(dirname "$0")"
python3 -B score.py
python3 -B verify_corrected.py

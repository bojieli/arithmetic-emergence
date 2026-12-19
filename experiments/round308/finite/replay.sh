set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
python3 -B score.py
python3 -B timing.py
python3 -B phasecheck.py
python3 -B aggregate.py

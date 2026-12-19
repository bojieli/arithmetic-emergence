set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 time.sha256
python3 -B measure.py > data.txt
python3 -B timed.py > times.txt
python3 -B scores.py > summary.txt
cat summary.txt

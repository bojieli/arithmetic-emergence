set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
py=${PYTHON:-python3}
"$py" sites.py
"$py" score.py >results.log
"$py" secondary.py >secondary.log
cat results.log secondary.log

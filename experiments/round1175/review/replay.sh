set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
py=${PYTHON:-python3}
"$py" jet.py
"$py" score.py
"$py" beyond.py

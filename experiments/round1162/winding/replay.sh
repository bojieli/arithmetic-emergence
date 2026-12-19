set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
py=${PYTHON:-python3}
"$py" costs.py > costs.log
"$py" verify.py
"$py" direct.py
"$py" score.py > score.log
cat score.log

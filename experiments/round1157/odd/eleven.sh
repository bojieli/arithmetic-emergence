set -eu
cd "$(dirname "$0")"
shasum -a 256 -c eleven.sha256
"${PYTHON:-python3}" eleven.py > eleven.log
cat eleven.log

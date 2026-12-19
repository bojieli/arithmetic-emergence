set -eu
for file in protocol code predictions score raw;do shasum -a 256 -c "$file.sha256";done
python3 predict.py
python3 phases.py
python3 diagnostics.py
shasum -a 256 -c replay.sha256

set -eu
for name in protocol code raw symmetry;do shasum -a 256 -c "$name.sha256";done
python3 verify.py
python3 symmetry.py
python3 analyze.py cubic main
for rule in edge affine; do python3 analyze.py "$rule";done
python3 strength.py
shasum -a 256 -c replay.sha256

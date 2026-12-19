set -eu
for f in protocol code raw;do shasum -a 256 -c "$f.sha256";done
python3 continuum.py
for rule in cubic edge affine; do for key in main off;do python3 width.py "$rule" "$key";done;done
python3 width.py summary
shasum -a 256 -c replay.sha256
python3 figure.py

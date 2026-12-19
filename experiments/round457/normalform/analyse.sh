set -eu
for name in freeze model shift side spectra score; do python3 "$name.py" >"$name.txt"; done

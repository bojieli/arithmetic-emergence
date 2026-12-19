set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
if test -s inverse.cc; then
 python3 check_inverse.py
fi
python3 run.py
python3 images.py
shasum -a 256 -c replay.sha256

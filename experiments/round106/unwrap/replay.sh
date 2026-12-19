set -eu
shasum -a 256 -c protocol.sha256 extra.sha256
python3 trial.py >run.log
python3 extra.py
python3 bound.py
shasum -a 256 -c replay.sha256

set -eu
shasum -a 256 -c protocol.sha256 longitudinal.sha256
python3 run.py >log.txt
python3 longitudinal.py >longitudinal.log
shasum -a 256 -c replay.sha256

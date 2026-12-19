set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
shasum -a 256 -c history.sha256
shasum -a 256 -c raw.sha256
python3 replay_retro.py
python3 analyze.py
shasum -a 256 -c result.sha256

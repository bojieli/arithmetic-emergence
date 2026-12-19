set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 design.sha256 followup.sha256 revised.sha256
if [ "${1:-}" = "--fresh" ];then sh acquire.sh; sh bank.sh; sh fresh.sh;fi
python3 blind.py
shasum -a 256 -c commit.sha256
python3 score.py >summary.txt
python3 joint.py
shasum -a 256 -c newcommit.sha256
python3 judge.py >new.txt
shasum -a 256 -c replay.sha256

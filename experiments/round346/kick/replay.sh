#!/bin/sh
set -eu
cd "$(dirname "$0")"
for input in protocol selection gentle extension audit; do shasum -a 256 -c "$input.sha256"; done
if [ "${1:-}" = --score ]; then
    python3 score.py >score.log
    python3 followup.py >followup.log
    python3 diagnostics.py
    cat score.log followup.log
    exit 0
fi
python3 profile.py >profile.log
python3 auditprofile.py >auditprofile.log
python3 main.py >main.log
python3 gentle.py >gentle.log
python3 extension.py >extension.log
python3 audit.py >audit.log
sh replay.sh --score

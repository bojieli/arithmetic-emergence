#!/bin/sh
set -eu
python3 verify.py "$@"
if [ "${1:-scores}" = scores ]; then python3 wired.py; fi

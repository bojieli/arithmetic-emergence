#!/bin/sh
set -eu
for label in "$@"; do
  case "$label" in
    active) score=finedirect ;;
    free) score=finebox ;;
    direct) score=direct ;;
    *) exit 2 ;;
  esac
  python3 scores.py "$score"
  if [ "$label" = free ]; then python3 phasecheck.py free; else python3 phasecheck.py "$score"; fi
  python3 variation.py "$label"
  python3 covector.py "$label"
  python3 register.py "$label"
  python3 certificate.py "$label"
  python3 causal.py "$label"
  python3 pathscore.py "$label"
done
python3 audit.py "$@"

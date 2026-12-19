#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 source.sha256
if [ "${1:-}" = scores ]; then
  shasum -a 256 -c archive.sha256
else
  python3 evolve.py >jobs.log
  python3 mode.py >modes.log
  python3 node.py >nodes.log
  python3 lattice.py >lattice.log
  python3 second.py >second.log
  python3 resonance.py >resonance.log
  python3 correct.py >correction.log
  python3 third.py >third.log
  python3 refine.py >refine.log
fi
python3 score.py >summary.log
python3 tones.py >tones.log
python3 comparison.py >comparison.log
python3 short.py >short.log
python3 verify.py

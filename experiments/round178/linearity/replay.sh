#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 freeze.sha256 higher.sha256 sweep.sha256 scaling.sha256 references.sha256
if [ "${1:-}" = scores ]; then
  shasum -a 256 -c pred.sha256 archived.sha256
else
  python3 run.py pred >timings.log
  python3 run.py truth >truth.log
  python3 sweep.py run >sweep.log
  python3 makehigher.py
  python3 panel.py >higher.log
  python3 scaling.py run >scaling.log
fi
python3 evaluate.py pred >pred.log
python3 evaluate.py higher >higher-scores.log
python3 mechanism.py >mechanism.log
python3 scaling.py >scaling.log
python3 sweep.py >sweep-scores.log
python3 margin.py >margin.log
cat pred.log higher-scores.log mechanism.log sweep-scores.log scaling.log

#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 evaluate.py pred >pred.log
python3 evaluate.py higher >higher-scores.log
python3 mechanism.py >mechanism.log
python3 scaling.py >scaling.log
python3 sweep.py >sweep-scores.log
python3 margin.py >margin.log
shasum -a 256 higher/*.gz scale/*.gz truth/*.gz sweep/*.gz evaluate.py mechanism.py margin.py pred.json higher.json >archived.sha256
sh replay.sh scores >/dev/null
shasum -a 256 -c archived.sha256

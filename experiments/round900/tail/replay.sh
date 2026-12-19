#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [[ ${1:-summary} == full ]]; then bash launch.sh; bash controls.sh; fi
../../round408/clocks/.venv/bin/python measure.py >stats.txt

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
until [[ -s ../../round1156/refine/k2.archive ]];do sleep 20;done
bash launch.sh |tee launch.log
sleep 10
bash monitor.sh

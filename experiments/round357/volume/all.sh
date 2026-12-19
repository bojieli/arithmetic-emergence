#!/bin/bash
set -eu
cd "$(dirname "$0")"
bash replay.sh
bash follow.sh
bash refine.sh
bash phase.sh
wc -l results.txt refinement.txt turnscore.txt phases.txt

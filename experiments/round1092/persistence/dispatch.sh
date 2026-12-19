#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md scoring.md score.py reduce.py freeze.sha256 inputs.sha256 evolve.cu run.py lane.sh worker.sh |mier-connect ssh cloudml2 -- 'mkdir /dev/shm/arithmetic-r1092 && ln -s /dev/shm/arithmetic-r1092 /public-tools/r1092 && cd /public-tools/r1092 && tar xkf - && bash lane.sh 1 pure rest 2 pure motion 3 mixed rest 4 mixed motion 5 weak rest 7 weak motion'

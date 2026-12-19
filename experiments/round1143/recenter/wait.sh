#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
until mier-connect ssh cloudml2 -- 'test -f /dev/shm/r1140/wide.bin';do sleep 20;done
bash fetch.sh fine
shasum -a 256 readings/*.npz >input.sha256
until [[ -f ../../round1140/wide/compact/wide-centroid.npz ]];do sleep 20;done
bash replay.sh

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
until [[ -s axial.archive ]];do sleep 30;done
bash path.sh k1 cloudml2 r1182 axial
bash replay.sh

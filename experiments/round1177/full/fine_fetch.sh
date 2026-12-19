#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fine
mier-connect ssh cloudml2 -- 'cd /dev/shm/r1177fine && grep -q DONE 1.log && grep -q DONE 2.log && sha256sum 1.csv 2.csv >returned.sha256 && tar cf - 1.csv 2.csv 1.log 2.log pids returned.sha256'|tar xf - -C fine
cd fine
shasum -a 256 -c returned.sha256

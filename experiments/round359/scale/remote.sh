#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/gaussian359.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - trial.py protocol.md follow.md cloudcheck.py branch.py radial.py branch.md mass.py mass.md | ssh cloudml "cd $d && tar xf -"
ssh cloudml "cd $d && export OPENBLAS_NUM_THREADS=1 && sha256sum protocol.md trial.py follow.md cloudcheck.py branch.py radial.py branch.md mass.py mass.md > inputs.sha256 && python3 trial.py > results.txt && python3 cloudcheck.py > check.txt && python3 branch.py > branch.txt && python3 mass.py > mass.txt && tar -cf - mass.txt branch.txt inputs.sha256 results.txt check.txt" | tar xf -

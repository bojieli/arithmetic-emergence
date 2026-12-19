#!/bin/sh
set -eu
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar -cf - spectrum.py initial.json config.py cases.py | ssh -T cloudml 'set -eu; d=$(mktemp -d); cd "$d"; trap '"'"'rm -f spectrum.py initial.json config.py cases.py; cd /; rmdir "$d"'"'"' EXIT; tar -xf -; OPENBLAS_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1 python3 spectrum.py' >spectrum.part 2>spectrum.log
mv spectrum.part spectrum.json

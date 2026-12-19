#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1
sha256sum -c hold.sha256
python3 archive.py >archiving.log
python3 integrity.py --strict >integrity.log
bash replay.sh analysis
python3 satellite.py >satellite.log
python3 frequencies.py >frequencies.log
python3 spectrum.py >spectrum.log
python3 fold.py >fold.log
python3 radiation.py >radiation.log
python3 beat.py >beat.log
python3 contrast.py >contrast.log
python3 gauss.py >gauss.log
python3 bundle.py
sha256sum -c manifest.sha256 > /dev/null
sha256sum -c points.sha256 > /dev/null
cat integrity.log
date -u

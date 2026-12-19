#!/bin/bash
set -eu
export OPENBLAS_NUM_THREADS=1
case "${1:-analysis}" in
 gpu)
   shift
   python3 profile.py >profile.log
   bash make.sh
   python3 replay.py "$@"
   ;;
 spectra)
   python3 restore.py
   python3 spectrum.py >spectrum.log
   python3 fold.py >fold.log
   python3 satellite.py >satellite.log
   python3 radiation.py >radiation.log
   python3 beat.py >beat.log
   python3 contrast.py >contrast.log
   python3 gauss.py >gauss.log
   python3 frequencies.py >frequencies.log
   ;;
 analysis)
   python3 audit.py >audit.log
   python3 analyze.py >metrics.log
   python3 tail.py >tail.log
   python3 kickmetrics.py >kicks-summary.log
   python3 match.py >match.log
   python3 periodic.py >periodic.log
   python3 offset.py >offset.log
   python3 images.py >images.log
    python3 travel.py >travel.log
   python3 delaylaw.py >delaylaw.log
   python3 holdmetrics.py >holdmetrics.log
   python3 validation.py >validation.log
   python3 mixing.py >mixing.log
   ;;
 *)
   echo 'Choose analysis, spectra or gpu plus optional case names.' >&2
   exit 1
   ;;
esac

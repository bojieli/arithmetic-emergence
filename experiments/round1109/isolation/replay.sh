#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
for p in frozen harmonic exterior axial forecast three data;do shasum -a 256 -c "$p.sha256";done
"$py" validate.py >validation.log
"$py" receiver.py >results.log
"$py" compare.py >compare.log
"$py" sensitivity.py >sensitivity.log
"$py" correction.py >corrected.log
"$py" axial.py >axialreplay.log
"$py" three.py >threereplay.log
"$py" history.py >history.log
"$py" phasebudget.py >budget.log
"$py" check_modes.py >check_modes.log

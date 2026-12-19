set -eu
p=../../round408/clocks/.venv/bin/python
f=../../round1114/transfer/compact
test -e "$f/axial-modes.npz"
shasum -c transfer.sha256
shasum -c holdout.sha256
shasum -c corrected.sha256
"$p" independent.py "$f" >transfer.log
"$p" corrected.py "$f" >corrected3.log
cd ../../round1110/scalar
shasum -c speed3.sha256
"$p" speed3.py >speed3.log

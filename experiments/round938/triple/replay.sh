set -eu
cd "$(dirname "$0")"
# Original primary protocol is the first paragraph. Secondary test appended later.
test "$(head -1 protocol.md |shasum -a256 |cut -d' ' -f1)" = "$(head -1 freeze.sha256|cut -d' ' -f1)"
tail -n +2 freeze.sha256 | shasum -a256 -c -
(cd ../../round939/scale && shasum -a256 -c freeze.sha256)
p=../../round408/clocks/.venv/bin/python
"$p" measure.py > latest.log
"$p" scale.py > scale.log
grep RMS latest.log scale.log
cd ../..
sh round941/intrinsic/prospective.sh triple >round941/intrinsic/triple.log
tail -20 round941/intrinsic/triple.log
cd round967/age
shasum -a256 -c freeze.sha256
p=../../round417/relational/.venv/bin/python
"$p" score.py > latest.log
grep -A8 '0 992' latest.log
cd ../../round979/memory
"$p" decompose.py > latest.log
"$p" neutral.py > neutral.log
grep ' 992 ' latest.log neutral.log

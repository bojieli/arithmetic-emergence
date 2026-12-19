set -eu
cd "$(dirname "$0")"
shasum -a256 -c freeze.sha256
(cd ../../round951/reunion && shasum -a256 -c freeze.sha256)
p=../../round408/clocks/.venv/bin/python
"$p" score.py >latest.log
"$p" compare.py >compare.log
"$p" summary.py >summary.log
cd ../..
sh round950/age/future.sh >round950/age/reunion.log

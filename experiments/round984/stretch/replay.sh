set -eu
cd "$(dirname "$0")"
P=../../round417/relational/.venv/bin/python
"$P" stretch984.py 2 3 >latest.log
"$P" angular.py 1 2 3 >angular.log
"$P" aligned.py 1 2 >aligned.log
"$P" combined.py >combined.log
cat combined.log

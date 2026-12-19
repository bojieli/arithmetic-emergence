set -eu
mier-connect ssh cloudml2 'cd /public-tools/r529; tar cf - w_*.npz'|tar -C data -xf -
mier-connect ssh cloudml2 'cd /public-tools/r529; cat angular.log'>angular.log
../../round417/relational/.venv/bin/python angles.py >angles.txt
../../round417/relational/.venv/bin/python combine.py >combined.txt
../../round417/relational/.venv/bin/python spectrum.py >spectrum.txt
../../round417/relational/.venv/bin/python wave.py >wave.txt
../../round417/relational/.venv/bin/python charged.py >charged.txt

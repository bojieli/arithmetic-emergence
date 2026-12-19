set -eu
mier-connect ssh cloudml2 'cd /public-tools/r523; tar cf - w_*.npz'|tar -C data -xf -
mier-connect ssh cloudml2 'cd /public-tools/r523; cat angular.log'>angular.log
../../round417/relational/.venv/bin/python angles.py >angles.txt
../../round417/relational/.venv/bin/python shape.py >shape.txt

set -eu
mier-connect ssh cloudml2 'cd /public-tools/r512/corrected; tar cf - w_*.npz'|tar -C data -xf -
mier-connect ssh cloudml2 'cd /public-tools/r512/corrected; cat angular.log'>angular.log
../../round417/relational/.venv/bin/python angles.py >angles.txt

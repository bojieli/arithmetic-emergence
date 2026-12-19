set -eu
COPYFILE_DISABLE=1 tar -cf - dual_rank.py dual_signal.py rank.py opt.py |ssh cloudml 'set -eu;export OPENBLAS_NUM_THREADS=1;d=$(mktemp -d);cd "$d";trap "rm -f *.py *.json;cd /;rmdir $d" EXIT;tar -xf -;python3 -B opt.py >&2;cat opt.json' >opt.part
mv opt.part opt.json

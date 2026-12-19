set -eu
COPYFILE_DISABLE=1 tar -cf - run.py model.py direct.py |ssh cloudml 'set -eu;export OPENBLAS_NUM_THREADS=1;d=$(mktemp -d);cd "$d";trap "rm -f *.py *.json;cd /;rmdir $d" EXIT;tar -xf -;python3 -B direct.py >&2;cat direct.json' >direct.part
mv direct.part direct.json

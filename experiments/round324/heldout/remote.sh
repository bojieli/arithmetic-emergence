set -eu
COPYFILE_DISABLE=1 tar -cf - choose.py rules.json design.json matrices.json micro.bin score.py | ssh cloudml 'set -eu;d=$(mktemp -d);cd "$d";trap "rm -f *.py *.json micro.bin;cd /;rmdir $d" EXIT;tar -xf -;OPENBLAS_NUM_THREADS=1 python3 -B score.py >&2;cat scores.json' >scores.part
mv scores.part scores.json

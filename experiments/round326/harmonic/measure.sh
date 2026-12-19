set -eu
COPYFILE_DISABLE=1 tar -cf - choose.py rules.json forecast.json micro.bin legacy.bin measure.py | ssh cloudml 'set -eu;d=$(mktemp -d);cd "$d";trap "rm -f *.py *.json *.bin;cd /;rmdir $d" EXIT;tar -xf -;OPENBLAS_NUM_THREADS=1 python3 -B measure.py >&2;cat scores.json' >scores.part
mv scores.part scores.json

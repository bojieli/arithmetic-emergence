set -eu
COPYFILE_DISABLE=1 tar -cf - dual_rank.py core.py run.py |ssh cloudml 'set -eu;export OPENBLAS_NUM_THREADS=1;d=$(mktemp -d);cd "$d";trap "rm -f *.py *.json;cd /;rmdir $d" EXIT;tar -xf -;python3 -B run.py >&2;cat results.json' >results.part
mv results.part results.json

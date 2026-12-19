set -eu
COPYFILE_DISABLE=1 tar -cf - rank.py full_rank.py bound.py choose.py dual_signal.py finite.py selected.json earlier.json |ssh cloudml 'set -eu;export OPENBLAS_NUM_THREADS=1;d=$(mktemp -d);cd "$d";trap "rm -f *.py *.json;cd /;rmdir $d" EXIT;tar -xf -;python3 -B finite.py >&2;cat results.json' >results.part
mv results.part results.json

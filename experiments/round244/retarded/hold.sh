set -eu
shasum -a 256 -c prediction.sha256
COPYFILE_DISABLE=1 tar -cf - dual_rank.py core.py clock.py acquire.py new.json |ssh cloudml 'set -eu;export OPENBLAS_NUM_THREADS=1;d=$(mktemp -d);cd "$d";trap "rm -f *.py *.json;cd /;rmdir $d" EXIT;tar -xf -;python3 -B acquire.py >&2;cat heldout.json' >heldout.part
mv heldout.part heldout.json

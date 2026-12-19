set -eu
tar -cf - rank.py spatial.py |ssh cloudml 'set -eu;export OPENBLAS_NUM_THREADS=1;d=$(mktemp -d);cd "$d";trap "rm -f rank.py spatial.py finite.json;cd /;rmdir $d" EXIT;tar -xf -;python3 -B spatial.py >&2;cat finite.json' >finite.part
mv finite.part finite.json

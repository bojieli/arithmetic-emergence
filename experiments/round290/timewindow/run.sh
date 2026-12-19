set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
ssh cloudml 'd=$(mktemp -d);cd "$d";trap "rm -f raw.json;cd /;rmdir $d" EXIT;OPENBLAS_NUM_THREADS=1 python3 >&2 && cat raw.json' <compute.py >raw.part
mv raw.part raw.json

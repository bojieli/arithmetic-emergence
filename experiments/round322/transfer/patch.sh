set -eu
script=$1;result=$2
shift 2
COPYFILE_DISABLE=1 tar -cf - protocol.md rules.json choose.py calc.py "$@" | ssh cloudml "set -eu;export OPENBLAS_NUM_THREADS=1;d=\$(mktemp -d);cd \"\$d\";trap 'rm -f *.py *.json *.bin protocol.md;cd /;rmdir \$d' EXIT;tar -xf -;python3 -B $script >&2;cat $result" >"$result.part"
mv "$result.part" "$result"

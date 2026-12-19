set -eu
files=$(mier-connect ssh cloudml2 'cd /public-tools/r523; ls [abcd]_*.npz')
missing=""
for file in $files; do [ -f data/"$file" ] || missing="$missing $file"; done
if [ -n "$missing" ];then mier-connect ssh cloudml2 "cd /public-tools/r523; tar cf - $missing"|tar -C data -xf -;fi
mier-connect ssh cloudml2 'cd /public-tools/r523;cat log'>log
../../round417/relational/.venv/bin/python analyze.py >checks.txt
../../round417/relational/.venv/bin/python archive.py >archived.txt
../../round417/relational/.venv/bin/python verify.py >verify.txt
../../round417/relational/.venv/bin/python compare.py >compare.txt
../../round417/relational/.venv/bin/python transfer.py >transfer.txt
../../round417/relational/.venv/bin/python archive.py --odd >archived_odd.txt

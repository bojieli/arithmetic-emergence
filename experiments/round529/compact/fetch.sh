set -eu
files=$(mier-connect ssh cloudml2 'cd /public-tools/r529; ls [abc]_*.npz')
missing=""
for file in $files; do [ -f data/"$file" ] || missing="$missing $file"; done
if [ -n "$missing" ];then mier-connect ssh cloudml2 "cd /public-tools/r529; tar cf - $missing"|tar -C data -xf -;fi
mier-connect ssh cloudml2 'cd /public-tools/r529;tar cf - *.log' |tar xf -
../../round417/relational/.venv/bin/python calibrate.py >calibrate.txt
../../round417/relational/.venv/bin/python analyze.py >scores.txt
../../round417/relational/.venv/bin/python verify.py >verify.txt

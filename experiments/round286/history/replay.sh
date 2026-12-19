set -eu
for k in protocol refine exact isolate late raw;do shasum -a 256 -c "$k.sha256";done
python3 -B direct.py
if [ "${FULL:-0}" = 1 ];then
 python3 -B exact.py
 python3 -B isolate.py
 sh run.sh
fi
python3 -B check.py
python3 -B late.py
shasum -a 256 -c raw.sha256

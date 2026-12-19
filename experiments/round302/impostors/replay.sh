set -eu
for f in protocol selection plan code raw;do shasum -a 256 -c "$f.sha256";done
python3 select_times.py
python3 build.py
if [ "${FULL:-0}" = 1 ];then sh run.sh;fi
python3 score.py
for f in plan code raw;do shasum -a 256 -c "$f.sha256";done

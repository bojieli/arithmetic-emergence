#!/bin/bash
set -euo pipefail
export COPYFILE_DISABLE=1
d=$(cat relay.path)
[[ "$d" =~ ^/dev/shm/arith346\.[a-zA-Z0-9]{8}$ ]]
case "$1" in
code) tar --no-xattrs -cf - score.py coast/score.py coast/interpolate.py early/evaluate.py early/odd.py | ssh -T cloudml "cd '$d' && tar xf -" ;;
upload)
 dir=$2; [[ "$dir" = coast || "$dir" = early || "$dir" = . ]]
 prefix=$3; [[ "$prefix" =~ ^d[0-9]L[0-9]{2}$ ]]
 tar --no-xattrs -cf - "$dir"/"$prefix"*.txt "$dir"/"$prefix"*.bin |ssh -T cloudml "cd '$d' && tar xf -" ;;
coast)
 ssh -T cloudml "set -eu;cd '$d'/coast; nice -n 12 python3 score.py >status.log; nice -n 12 python3 interpolate.py >shifts.log;tar cf - status.log shifts.log results.json pairs.json interpolation.json"|tar -C coast -xf - ;;
early)
 ssh -T cloudml "set -eu;cd '$d'/early;nice -n 12 python3 evaluate.py >status.log;nice -n 12 python3 odd.py >odd.log;tar cf - status.log odd.log results.json pairs.json odd.json" |tar -C early -xf - ;;
*) exit 2 ;;
esac

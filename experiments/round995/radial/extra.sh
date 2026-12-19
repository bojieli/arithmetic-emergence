#!/bin/bash
set -eu
sed 's/if name==.compact.:/if name in ["r400","r800"]:/;s/a=np.clip((96-r\*c)\/16,0,1)/a=np.clip((int(name[1:])-r)\/100,0,1)/' surface.py >outer.py
for name in r400 r800; do
 pids=()
 for tag in weak mixed pure; do
  ../../round408/clocks/.venv/bin/python outer.py "$tag" .5 .04 "$name" & pids+=("$!")
 done
 for p in "${pids[@]}";do wait "$p";done
done

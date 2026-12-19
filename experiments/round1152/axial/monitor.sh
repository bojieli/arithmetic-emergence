#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while true; do
 date
 if mier-connect ssh cloudml2 -- 'cd /dev/shm/r1152 || exit 1
for tag in axial;do printf "%s " "$tag";tail -1 "$tag.log";done
nvidia-smi -i 3 --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
while read g tag pid;do if test -f "$tag.bin";then echo FINISHED "$tag";elif ! kill -0 "$pid" 2>/dev/null;then echo FAILED "$tag";fi;done < pids' >status.tmp;then
   mv status.tmp status
   cat status
   if grep -q '^FAILED' status;then exit 2;fi
   if test "$(grep -c '^FINISHED' status)" -eq 1;then break;fi
 fi
 sleep 120
done
bash fetch.sh
shasum -a 256 compact/*.npz >compact.sha256

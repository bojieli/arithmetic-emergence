#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
while :;do
 if [ "$(ls compact/*_900_*.npz|wc -l)" -ge 48 ];then
  if mier-connect ssh cloudml2 -- 'cd /public-tools/r1092;ls *_900_*.npz;tail -n 2 extra*.log;df -h /dev/shm' >extra.now;then
   n=$(grep -c '900_.*npz$' extra.now)
   date
   echo "$n"
   if [ "$n" -gt "$(ls compact/*_900_*.npz|wc -l)" ];then
    if bash fetch.sh && bash aux.sh;then
     python score.py >results.log
     python secondary.py >secondary.log
    fi
   fi
   if [ "$n" = 60 ] && [ "$(ls aux/*.npz|wc -l)" -eq 60 ];then break;fi
  fi
 fi
 sleep 30
done

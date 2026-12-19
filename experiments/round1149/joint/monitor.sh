#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=../../round408/clocks/.venv/bin/python3
for i in {1..100};do
 date
 if [ ! -e ../../round1142/spatial/compact/scaled.npz ] && mier-connect ssh cloudml2 -- 'cd /dev/shm/r1142;tail -n1 *.log;test -e scaled.bin && test -e rest.bin'; then 
   (cd ../../round1142/spatial;bash fetch.sh >fetch.log 2>&1; "$py" transfer.py --k2 >results.log;tail -n12 results.log)
   "$py" joint.py --forecast >forecast.log
   shasum -a 256 joint.py forecast.log ../../round1142/spatial/compact/*.npz >forecast.sha256
   tail -n15 forecast.log
 fi
 if [ ! -e ../../round1147/wide/compact/wide.npz ] && mier-connect ssh cloudml -- 'cd /dev/shm/r1147;tail -n1 *.log;test -e wide.bin && test -e rest.bin';then 
   (cd ../../round1147/wide; bash fetch.sh >fetch.log 2>&1; "$py" transfer.py >results.log;tail -n12 results.log)
 fi
 if [ ! -e compact/scaled.npz ] && mier-connect ssh cloudml -- 'cd /dev/shm/r1149;tail -n1 *.log;test -e scaled.bin';then
   bash fetch.sh >fetch.log 2>&1
   "$py" joint.py >interim.log
   tail -n16 interim.log
 fi
 if [ ! -e compact/rest.npz ] && mier-connect ssh cloudml2 -- 'cd /dev/shm/r1149;tail -n1 *.log;test -e rest.bin';then
   bash fetch-rest.sh >fetch-rest.log 2>&1
 fi
 if [ -e compact/rest.npz ] && [ -e compact/scaled.npz ];then
   "$py" joint.py >results.log
   tail -n18 results.log
   exit 0
 fi
 sleep 120
done
exit 1

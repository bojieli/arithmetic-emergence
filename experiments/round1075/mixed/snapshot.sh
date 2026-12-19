#!/bin/sh
set -eu
cd "$(dirname "$0")"
mier-connect ssh cloudml3 -- 'cd /public-tools/r1075; for f in *_?200_.04_720_2.txt;do if [ -s "$f" ] && [ "$(wc -l < "$f")" -eq 4326 ];then echo "$f";echo "${f%.txt}.npy";fi;done|tar cf - -T -' | tar xf -

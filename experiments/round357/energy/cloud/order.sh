#!/bin/sh
# Run from the staged cloudml round357/energy directory. No local computation needed.
set -eu
sed -e 's/v=C(u,w)/v=C(w,u)/' -e 's/{1,2,4,8}/{1}/' -e 's/{.5,-.5,0.}/{.5}/' -e 's/t<=160/t<=0/' energy.cpp > testorder.cpp
clang++ -std=c++17 -O3 -ffp-contract=off -fcx-limited-range testorder.cpp -o testorder
dd if=/dev/zero of=blank bs=1280000 count=1 2>/dev/null
OPENBLAS_NUM_THREADS=1 python3 -B blocks.py 1 testdat
./testorder 1 testdat blank | cut -f1-15 -d' ' >launch_reversed.txt
awk '$4==.5 && $5==1 && $6==0' raw1.txt | cut -f1-15 -d' ' >launch_linux.txt
python3 - <<'PY'
def data(k):return [[float(u)for u in x.split()]for x in open("launch_"+k+".txt")]
for k in ("linux","reversed"):
 a,b=data("original"),data(k)
 assert len(a)==len(b)==16
 print(k,max(abs(v-w) for y,z in zip(a,b)for v,w in zip(y,z)))
PY

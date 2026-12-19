#!/bin/bash
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
for s in 2 4; do
 sed -e "s/if(t<160)m.step(a,g,1);/if(t<160)for(int j=0;j<$s;j++)m.step(a,g\/$s,1);/" -e 's/for(int filter:{0,1})/for(int filter:{1})/' -e 's/for(double g:{0.,.5,-.5})/for(double g:{.5})/' -e 's/seed<2000/seed<0/' volume.cpp > "$d/r.cpp"
 clang++ -I. -O3 -std=c++17 -fcx-limited-range "$d/r.cpp" -o "$d/run"
 python3 -B blocks.py 20 "$d/B" 1 $(awk "BEGIN{print 1/$s}")
 "$d/run" 20 "$d/B" > "step$s.txt"
done
python3 refined.py > refinement.txt

set -euo pipefail
cd "$(dirname "$0")"
mkdir -p data
for r in 1 2;do
 d=$(cat ../../round383/restore/host$r)
 ssh cloudml2 "cd $d && tar cf - r${r}_12_250_*dat r${r}_12_250_*json" |tar xf - -C data
 d=$(cat ../../round381/project/host$r)
 ssh cloudml "cd $d && tar cf - r${r}_c10_a12_0.* r${r}_c10_a12_rest.*" |tar xf - -C data
done

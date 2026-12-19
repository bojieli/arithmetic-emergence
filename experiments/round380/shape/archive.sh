set -eu
cd "$(dirname "$0")"
for r in 1 2;do
 p=data$r; mkdir -p "$p"; d=$(cat ../../round379/relax/host$r)
 ssh cloudml "cd $d && tar cf - profile20.bin t${r}_10_250_0_0.* t${r}_10_250_22_3.* t${r}_10_250_31_3.* t${r}_12_250_0_0.* t${r}_12_250_22_$((4-r)).* t${r}_12_250_31_3.*" |tar xf - -C "$p"
done

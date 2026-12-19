set -eu
for spec in cloudml4:1.02 cloudml5:0.98 cloudml3:0.98;do
 host=${spec%:*};speed=${spec#*:}
 mkdir -p "$speed"
 ssh "$host" "cd /public-tools/r567/$speed && find . -name 'mixed_*_2100_*.npz' -print0|tar -cf - --null -T -"|tar -xf - -C "$speed"
done

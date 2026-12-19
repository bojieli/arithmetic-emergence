set -eu
for h;do
 mier-connect ssh "$h" -- 'cd /public-tools/r772 && tar cf - *_440.bin' | tar xf -
done

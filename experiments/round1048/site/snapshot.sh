set -eu
for host in cloudml4 cloudml3;do
 mier-connect ssh "$host" -- 'cd /public-tools/r1048;for f in *_960_2.txt; do if [ -s "$f" ];then echo "$f";echo "${f%.txt}.npy";echo "${f%.txt}.vol.npy";fi;done|tar cf - -T -' |tar xf -
done

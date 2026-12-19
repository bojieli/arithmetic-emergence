set -eu
for host in cloudml3 cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r1060;for f in *_720_2.txt; do if [ -s "$f" ];then echo "$f";echo "${f%.txt}.npy";echo "${f%.txt}.vol.npy";fi;done|tar cf - -T -' |tar xf -
done

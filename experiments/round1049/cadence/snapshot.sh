set -eu
for host in cloudml4 cloudml5;do
 mier-connect ssh "$host" -- 'cd /public-tools/r1049;for f in *_960_2.txt; do if [ -s "$f" ];then echo "$f";echo "${f%.txt}.npy";fi;done|tar cf - -T -' |tar xf -
done

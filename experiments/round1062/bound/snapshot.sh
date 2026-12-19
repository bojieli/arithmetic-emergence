set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r1062;for f in *_960_2.txt;do if [ -s "$f" ];then echo "$f";echo "${f%.txt}.npy";fi;done |tar cf - -T -'|tar xf -

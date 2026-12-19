set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r1077;for f in *_2.txt;do if [ -s "$f" ] && [ "$(wc -l < "$f")" -gt 100 ];then echo "$f";echo "${f%.txt}.npy";fi;done|tar cf - -T -'|tar xf -

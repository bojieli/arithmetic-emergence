set -eu
mier-connect ssh cloudml -- 'cd /public-tools/r1073;for f in high_*_2.txt;do if [ -s "$f" ] && [ "$(wc -l < "$f")" -gt 100 ];then echo "$f";echo "${f%.txt}.npy";fi;done|tar cf - -T -'|tar xf -

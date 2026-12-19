set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r859b;for f in *240.txt;do if test -s "$f";then echo "$f";echo "${f%.txt}.npy";fi;done|tar cf - -T -'|tar xf -

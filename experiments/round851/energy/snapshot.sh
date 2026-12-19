set -eu
mier-connect ssh cloudml5 -- 'cd /public-tools/r851;for p in *240.txt;do if test -s "$p";then echo "$p";echo "${p%.txt}.log";fi;done |tar cf - -T -' |tar xf -

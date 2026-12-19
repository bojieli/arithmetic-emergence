set -eu
mier-connect ssh cloudml4 -- 'cd /public-tools/r854;for p in *480.txt;do if test -s "$p";then echo "$p";echo "${p%.txt}.log";fi;done |tar cf - -T -' |tar xf -

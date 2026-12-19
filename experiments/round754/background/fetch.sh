set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r754; for f in *.txt;do if test -f "$f";then echo "$f";echo "${f%.txt}.log";fi;done|tar cf - -T -'|tar xf -

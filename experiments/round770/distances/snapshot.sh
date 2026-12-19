set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r770;find . -name "*_760_2.txt" |tar cf - -T -'|tar xf -
mier-connect ssh cloudml5 -- 'cd /public-tools/r770;find . -name "*_760_2.txt" |tar cf - -T -'|tar xf -

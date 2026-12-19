set -euo pipefail
mkdir -p alt
mier-connect ssh cloudml2 -- 'cd /dev/shm/arithmetic-r1093alt && for j in 0 1 2 3; do if grep -q DONE "$j.log" 2>/dev/null;then echo "$j.log";ls "${j}_"*.npy;fi;done|tar cf - -T -'|tar xf - -C alt

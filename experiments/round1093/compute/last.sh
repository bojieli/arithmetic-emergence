set -euo pipefail
while :; do
  if mier-connect ssh cloudml2 -- 'cd /dev/shm/arithmetic-r1093alt && tail -1 3.log && grep DONE all.log';then break;fi
  sleep 20
done
bash altfetch.sh
sh replay.sh

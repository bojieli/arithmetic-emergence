set -euo pipefail
for host in cloudml3 cloudml2;do
  mier-connect ssh "$host" -- 'cd /dev/shm/arithmetic-r1093 && test "$(grep -l DONE ?.log|wc -l)" -eq "$(wc -l <pids)" && tar cf - ?_*.npy ?.log pids' | tar xf -
  mv pids pids.$host
done

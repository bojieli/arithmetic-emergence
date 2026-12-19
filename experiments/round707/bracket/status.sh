set -eu
for host in cloudml2 cloudml3 cloudml4 cloudml;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r707 && cat pids && ls -l *.raw && tail -n 2 *.log')&
done
wait

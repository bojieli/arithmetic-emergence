set -eu
for host in cloudml cloudml4;do
 mier-connect ssh "$host" -- 'cd /public-tools/r624;while read gpu pid; do if test "$(readlink /proc/$pid/cwd)" = "$PWD" && test "$(readlink /proc/$pid/exe)" = "$PWD/radial";then kill "$pid";fi;done <pids'
done

set -eu
mkdir -p "$1"
cd "$1"
mier-connect ssh cloudml -- "cd /dev/shm/arithmetic-r1091/$1 && for i in 0 1 2 3;do test \"\$(grep -c completed log\$i)\" = \"\$(wc -l <plan\$i)\" || exit 1;done && tar czf - lane?.txt log? pids" | tar xzf -

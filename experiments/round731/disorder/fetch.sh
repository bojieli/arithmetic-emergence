set -eu
host=$1;shift
dirs=""
for lane in "$@"; do dirs="$dirs data$lane lane$lane.log";done
mier-connect ssh "$host" -- "cd /public-tools/r731 && tar cf - $dirs" | tar xf -

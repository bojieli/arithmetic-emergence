set -eu
h=$1;shift
files=""
for name in "$@";do case "$name" in pair*) files="$files ${name}_0.001.bin";;esac;done
COPYFILE_DISABLE=1 tar cf - lane.sh run.cu $files |mier-connect ssh "$h" -- "mkdir /public-tools/r704 && cd /public-tools/r704 && tar xkf - && sh lane.sh $*"

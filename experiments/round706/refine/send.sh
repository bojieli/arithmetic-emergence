set -eu
h=$1;shift
files=""
for name in "$@";do case "$name" in pair*|orbit*) files="$files ${name}_1e-05.bin";;esac;done
COPYFILE_DISABLE=1 tar cf - lane.sh run.cu $files |mier-connect ssh "$h" -- "mkdir /public-tools/r706 && cd /public-tools/r706 && tar xkf - && sh lane.sh $*"

set -eu
h=$1;shift
files=''
for arg;do case "$arg" in ?) ;; *) files="$files ${arg}_1e-05.bin";; esac;done
COPYFILE_DISABLE=1 tar cf - lane.sh run.cu $files | mier-connect ssh "$h" -- "mkdir /public-tools/r693 && cd /public-tools/r693 && tar xkf - && sh lane.sh $*"

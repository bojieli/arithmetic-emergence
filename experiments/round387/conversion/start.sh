set -eu
cd "$(dirname "$0")"
src=$(cat ../../round386/box/host0)
d=$(ssh cloudml2 'mktemp -d /tmp/conversion387.XXXXXXXX')
echo "$d">host
COPYFILE_DISABLE=1 tar cf - launch.py protocol.md batch | ssh cloudml2 "cd $d && tar xf - 2>/dev/null && cp $src/sym[12] $src/sym[12].cu $src/profile?.bin . && bash batch"

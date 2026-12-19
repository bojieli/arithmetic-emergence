set -eu
h=$1;shift
files=''
for k; do case "$k" in ?) ;; *) files="$files random665${k}_1e-05.bin";;esac;done
scp -O more.sh $files "$h:/public-tools/r665/"
while [ $# -gt 0 ]; do
 g=$1;shift;ks=''
 while [ $# -gt 0 ] && [ ${#1} -gt 1 ];do ks="$ks $1";shift;done
 mier-connect ssh "$h" -- "cd /public-tools/r665 && test ! -e extra$g.pid && (nohup sh more.sh $g $ks </dev/null >extra$g.log 2>&1 & echo \$! >extra$g.pid)"
done

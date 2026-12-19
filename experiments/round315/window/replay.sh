set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 accuracy.sha256 followup.sha256
python3 -B cone.py 12 5 > coarse.txt
python3 -B cone.py 24 9 > fine.txt
python3 -B verify_cone.py > checks.txt
for s in base axis mixed sixth; do
 export STENCIL=$s
 if [ "$s" != base ];then
  if [ "$s" != sixth ];then python3 -B revised.py 12 5 > $s-low.txt;fi
  python3 -B revised.py 24 9 > $s.txt
 fi
 python3 -B high.py 48 14 > $s-hi.txt
 if [ "$s" != sixth ];then python3 -B receiver.py > receiver-$s.txt;fi
done
python3 -B score.py > summary.txt
cat summary.txt

set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 predicted.sha256 center.sha256
for s in base axis mixed sixth;do
 export STENCIL=$s
 python3 -B orient.py 8 12 > $s-low.txt
 python3 -B orient.py 16 24 > $s.txt
 if [ "$s" = mixed ] || [ "$s" = sixth ];then
  python3 -B center.py orig > center-$s.txt
  python3 -B center.py curl > curl-$s.txt
 fi
done
python3 -B score.py > summary.txt
cat summary.txt

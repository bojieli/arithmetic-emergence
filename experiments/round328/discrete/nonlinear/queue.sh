set -eu
while ! test -s ../../../round308/finite/1-79.dat;do sleep 15;done
for f in protocol code;do shasum -a 256 -c "$f.sha256";done
for d in 1 2 4 8;do
 python3 detached.py R328 "$d"
 python3 score.py "$d"
done

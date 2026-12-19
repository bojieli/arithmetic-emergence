set -eu
while ! test -s ../../round328/discrete/nonlinear/8.bin;do
 test "$(date -u +%Y%m%d%H%M)" -lt 202612140623
 sleep 15
done
shasum -a 256 -c frozen.sha256
for d in 1 2 4 8 16;do
 python3 detached.py R345 "$d"
 python3 score.py "$d"
done

set -eu
while ! test -s ../../round345/receiver/16.bin;do
 test "$(date -u +%Y%m%d%H%M)" -lt 202612140623
 sleep 10
done
shasum -a 256 -c frozen.sha256
for d in 8 16 32 64 128;do
 python3 detached.py R351 "$d"
done

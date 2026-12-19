set -eu
while ! test -s ../../round306/beam/d3.bin;do sleep 5;done
for key in same d2 d3 wide large;do
 if ! test -s "$key.bin";then
  LIMIT=$(python3 -c 'import time,datetime;print(int(datetime.datetime(2026,12,14,6,24,tzinfo=datetime.timezone.utc).timestamp()-time.time()))')
  test "$LIMIT" -gt 60
  ssh cloudml2 'grep MemAvailable /proc/meminfo'|python3 -c 'import sys;assert int(sys.stdin.read().split()[1])*1024>220e9'
  GPU=4 LIMIT=$LIMIT sh launch.sh "$key"
 fi
 if [ "$key" = same ];then cmp same.bin ../../round306/beam/d2.bin;fi
 python3 analysis.py "$key" || echo "Review low flux in $key"
done

set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,14,5,24,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../../round254/frequency/fine.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
for key in d2 wide d3;do
 if test -s "$key.bin";then continue;fi
 LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 60 ];then exit 1;fi;export LIMIT
 ssh cloudml 'grep MemAvailable /proc/meminfo'|python3 -c 'import sys;assert int(sys.stdin.read().split()[1])*1024>170e9'
 sh launch.sh "$key"
done

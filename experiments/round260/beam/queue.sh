set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,14,3,24,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../../round254/frequency/fine.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
for key in coarse weaker wide middle wider;do
 if test -s "$key.bin";then continue;fi
 LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 30 ];then exit 1;fi;export LIMIT;date -u;echo "$key"
 ssh cloudml "grep MemAvailable /proc/meminfo" | python3 -c 'import sys;assert int(sys.stdin.read().split()[1])*1024>150e9'
 sh launch.sh "$key"
 python3 analysis.py "$key"
done

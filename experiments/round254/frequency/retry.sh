set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,14,5,24,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../../round284/nocounter/transit/middle.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
if ! test -s fine.bin;then
 LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 30 ];then exit 1;fi;export LIMIT;date -u
 ssh cloudml "grep MemAvailable /proc/meminfo" | python3 -c 'import sys;assert int(sys.stdin.read().split()[1])*1024>300e9'
 sh launch.sh fine
fi
sh verify.sh

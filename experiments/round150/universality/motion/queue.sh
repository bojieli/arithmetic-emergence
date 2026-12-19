set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,13,23,44,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../rest/blend2half.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
for key in main weak off half large veryearly early front tail late fine reverse halfsource other fineweak finehalf;do 
 if test -s "$key.bin";then continue;fi
 LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 30 ];then exit 1;fi;export LIMIT;date -u;echo "$key";sh launch.sh "$key"
done
